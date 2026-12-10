import contextlib
import io
import unittest
from unittest.mock import patch

import adventure


class AdventureStoryTests(unittest.TestCase):
    def reachable_from(self, start):
        reached = set()
        pending = [start]
        while pending:
            scene_name = pending.pop()
            if scene_name in reached:
                continue
            reached.add(scene_name)
            pending.extend(
                target for _, target in adventure.SCENES[scene_name]["choices"]
            )
        return reached

    def test_every_choice_targets_an_existing_scene(self):
        for scene in adventure.SCENES.values():
            for _, target in scene["choices"]:
                with self.subTest(target=target):
                    self.assertIn(target, adventure.SCENES)

    def test_every_scene_is_reachable_from_start(self):
        self.assertEqual(self.reachable_from("issue"), set(adventure.SCENES))

    def test_an_ending_is_reachable_from_every_scene(self):
        endings = {
            name
            for name, scene in adventure.SCENES.items()
            if not scene["choices"]
        }
        for scene_name in adventure.SCENES:
            with self.subTest(scene=scene_name):
                self.assertTrue(self.reachable_from(scene_name) & endings)

    def test_invalid_input_including_superscript_two_is_reprompted(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["not a number", "²", "1", "1"]):
            with contextlib.redirect_stdout(output):
                adventure.play()

        self.assertEqual(output.getvalue().count("Please enter a number"), 2)
        self.assertIn("Your adventure pauses here.", output.getvalue())

    def test_always_choosing_one_does_not_win(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["1", "1"]):
            with contextlib.redirect_stdout(output):
                adventure.play()

        self.assertIn("Your adventure pauses here.", output.getvalue())
        self.assertNotIn("Congratulations!", output.getvalue())


if __name__ == "__main__":
    unittest.main()
