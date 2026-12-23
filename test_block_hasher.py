import unittest

from block_hasher import (
    GENESIS_PREVIOUS_HASH,
    count_different_bits,
    hash_block,
    main,
    sha256,
    verify_block,
)

PREV = GENESIS_PREVIOUS_HASH


class Sha256Tests(unittest.TestCase):
    def test_matches_the_published_test_value(self):
        # "abc" is the standard example from NIST's SHA-256 documents.
        self.assertEqual(
            sha256("abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_length_is_fixed_for_any_input(self):
        for text in ("", "a", "a" * 10_000, "بلاک چین"):
            self.assertEqual(len(sha256(text)), 64)

    def test_one_small_change_flips_about_half_the_bits(self):
        changed = count_different_bits(sha256("Ali pays Sara 10"), sha256("Ali pays Sara 11"))
        self.assertTrue(90 < changed < 166)

    def test_same_hash_has_no_different_bits(self):
        self.assertEqual(count_different_bits(sha256("x"), sha256("x")), 0)


class BlockTests(unittest.TestCase):
    def setUp(self):
        self.recorded = hash_block(1, "Ali pays Sara 10", PREV)

    def test_untouched_block_verifies(self):
        self.assertTrue(verify_block(self.recorded, 1, "Ali pays Sara 10", PREV))

    def test_changing_any_field_is_detected(self):
        self.assertFalse(verify_block(self.recorded, 2, "Ali pays Sara 10", PREV))
        self.assertFalse(verify_block(self.recorded, 1, "Ali pays Sara 1000", PREV))
        self.assertFalse(verify_block(self.recorded, 1, "Ali pays Sara 10", "f" * 64))

    def test_fields_cannot_slide_into_each_other(self):
        self.assertNotEqual(hash_block(1, "23", PREV), hash_block(12, "3", PREV))

    def test_garbage_hash_is_rejected(self):
        self.assertFalse(verify_block("not a hash", 1, "Ali pays Sara 10", PREV))


class CommandLineTests(unittest.TestCase):
    def test_exit_code_shows_the_result(self):
        recorded = hash_block(1, "Ali pays Sara 10", PREV)
        self.assertEqual(main(["verify", recorded, "--index", "1", "--data", "Ali pays Sara 10"]), 0)
        self.assertEqual(main(["verify", recorded, "--index", "1", "--data", "Ali pays Sara 99"]), 1)


if __name__ == "__main__":
    unittest.main()
