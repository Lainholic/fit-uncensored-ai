import io
import json
import sys
import unittest
from contextlib import nullcontext, redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_tiers
import detect_pc
import free_vram
import make_modelfile
import pick_model
import scene_helper


class HardwareTests(unittest.TestCase):
    def test_selects_gpu_with_more_free_memory(self):
        rows = "GPU, busy, 24576, 24000\nGPU, available, 8192, 2048\nUnreadable, [N/A], [N/A]"
        with patch.object(detect_pc, "run", return_value=rows):
            gpu = detect_pc.gpu()
        self.assertEqual(gpu["name"], "GPU, available")
        self.assertEqual(gpu["vram_free_gb"], 6.0)

    def test_reads_macos_memory_as_bytes(self):
        with patch.object(detect_pc.sys, "platform", "darwin"), patch.object(
            detect_pc, "run", return_value=str(24 * 2**30)
        ) as run:
            self.assertEqual(detect_pc.ram_gb(), 24.0)
        run.assert_called_once_with(["sysctl", "-n", "hw.memsize"])

    @unittest.skipUnless(sys.platform == "win32", "requires Windows")
    def test_windows_reports_positive_memory(self):
        self.assertGreater(detect_pc.ram_gb(), 0)


class CatalogTests(unittest.TestCase):
    def test_used_vram_constrains_bundled_candidates(self):
        tier = next(tier for tier in pick_model.TIERS if tier[0] == "gpu8")
        memory = pick_model.budget(8, None, 1.77)
        result, _ = pick_model.read_snapshot(tier, memory)
        self.assertEqual(result["budget_gb"], 6.23)
        self.assertTrue(result["models"])
        for model in result["models"]:
            self.assertLessEqual(model["size_gb"] * pick_model.GB_TO_GIB + 1.5, memory)
        constrained, _ = pick_model.read_snapshot(tier, pick_model.budget(8, None, 6))
        self.assertFalse(constrained["models"])

    def test_live_timeout_falls_back_to_dated_catalog(self):
        args = ["pick_model.py", "--tier", "gpu8", "--live", "--lang", "en"]
        with (
            patch("sys.argv", args),
            patch.object(pick_model, "fetch_live", side_effect=TimeoutError),
            redirect_stdout(io.StringIO()) as out,
            redirect_stderr(io.StringIO()) as err,
        ):
            pick_model.main()
        self.assertIn("Bundled catalog date:", out.getvalue())
        self.assertIn("    Model ID: hf.co/", out.getvalue())
        self.assertNotIn("ollama run", out.getvalue())
        self.assertIn("Using the bundled catalog", err.getvalue())

    def test_ram_between_tiers_uses_actual_capacity(self):
        args = ["pick_model.py", "--ram", "15.1", "--lang", "en"]
        with patch("sys.argv", args), redirect_stdout(io.StringIO()) as out:
            pick_model.main()
        self.assertIn("CPU-only RAM 15.1 GiB", out.getvalue())
        self.assertIn("memory budget 9.06 GiB", out.getvalue())
        self.assertEqual(out.getvalue().count("    Model ID: "), 3)

    def test_refresh_fetches_once_and_cleans_up_if_replace_fails(self):
        output = Path("example") / "tiers.json"
        temporary = output.with_name("temp-example")
        buffer = io.StringIO()
        buffer.name = str(temporary)
        with (
            patch.object(build_tiers, "fetch_live", return_value=([{}], "source-digest")) as fetch,
            patch.object(build_tiers, "select", return_value={"models": [{"name": "fixture"}]}),
            patch.object(build_tiers.tempfile, "NamedTemporaryFile", return_value=nullcontext(buffer)),
            patch.object(build_tiers.os, "replace", side_effect=PermissionError) as replace,
            patch.object(Path, "unlink") as unlink,
            self.assertRaises(PermissionError),
        ):
            build_tiers.refresh(output)
        fetch.assert_called_once()
        replace.assert_called_once_with(temporary, output)
        unlink.assert_called_once_with(missing_ok=True)
        self.assertEqual(json.loads(buffer.getvalue())["source_sha256"], "source-digest")


class SetupHelperTests(unittest.TestCase):
    def test_modelfile_rejects_nonpositive_context(self):
        with patch("sys.argv", ["make_modelfile.py", "example", "-1"]), redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit) as error:
                make_modelfile.main()
        self.assertEqual(error.exception.code, 2)

    def test_unloading_continues_after_one_error(self):
        replies = [{"models": [{"name": "one"}, {"name": "two"}]}, OSError(), {"done_reason": "unload"}, None]
        with (
            patch("sys.argv", ["free_vram.py", "--lang", "en"]),
            patch.object(free_vram, "call", side_effect=replies) as call,
            redirect_stdout(io.StringIO()) as out,
            redirect_stderr(io.StringIO()) as err,
        ):
            self.assertEqual(free_vram.main(), 1)
        self.assertEqual(call.call_count, 4)
        self.assertIn("unload failed: one", err.getvalue())
        self.assertIn("unload acknowledged: two", out.getvalue())
        self.assertTrue(call.call_args.args[0].endswith("/free"))

    def test_status_only_reads_model_list(self):
        with (
            patch("sys.argv", ["free_vram.py", "--status"]),
            patch.object(free_vram, "call", return_value={"models": []}) as call,
            redirect_stdout(io.StringIO()),
        ):
            self.assertEqual(free_vram.main(), 0)
        call.assert_called_once_with("http://127.0.0.1:11434/api/ps")

    def test_scene_rejects_blank_and_truncated_output(self):
        replies = [{"done": True, "response": ""}, {"done": True, "done_reason": "length", "response": "cut off"}]
        for reply in replies:
            response = nullcontext(io.StringIO(json.dumps(reply)))
            with (
                self.subTest(reply=reply),
                patch("sys.argv", ["scene_helper.py", "idea", "--lang", "en"]),
                patch("urllib.request.urlopen", return_value=response),
                self.assertRaises(SystemExit) as error,
            ):
                scene_helper.main()
            self.assertIn("did not return a complete", str(error.exception))
