"""
Automated Unit Test Suite for Student ID Lookup Table (Term Work-3, Question 1)
Covers prime capacity m=11, 12-digit LIET roll numbers, linear probing,
tombstone preservation, tombstone reclamation, in-place update, and m=7 dry run.
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from student_hash_lookup import StudentHashTable, TOMBSTONE


class TestStudentHashLookup(unittest.TestCase):
    def test_collision_cluster_and_tombstone_m11(self) -> None:
        ht = StudentHashTable(capacity=11)

        # All three IDs differ by multiples of 11, so they share home slot 2 (mod 11 == 2)
        ok1, slot1, p1 = ht.insert(160925733421, "Aarav Sharma", "CSE B3-F")
        ok2, slot2, p2 = ht.insert(160925733432, "Zoya Fatima", "CSE B3-F")
        ok3, slot3, p3 = ht.insert(160925733443, "Kabir Rao", "CSE B3-F")

        self.assertTrue(ok1 and ok2 and ok3)
        self.assertEqual((slot1, p1), (2, 1))
        self.assertEqual((slot2, p2), (3, 2))
        self.assertEqual((slot3, p3), (4, 3))

        # Delete cluster head (slot 2) -> becomes TOMBSTONE
        deleted, d_slot, d_probes = ht.delete(160925733421)
        self.assertTrue(deleted)
        self.assertEqual((d_slot, d_probes), (2, 1))
        self.assertIs(ht.table[2], TOMBSTONE)

        # Search past tombstone must still locate 160925733443 at slot 4
        rec, s_slot, s_probes = ht.search(160925733443)
        self.assertIsNotNone(rec)
        self.assertEqual(rec.name, "Kabir Rao")
        self.assertEqual((s_slot, s_probes), (4, 3))

    def test_in_place_update_existing_id(self) -> None:
        ht = StudentHashTable(capacity=11)
        ht.insert(160925733421, "Aarav Sharma", "CSE B3-F")
        ok, slot, _ = ht.insert(160925733421, "Aarav S.", "CSE B3-A")
        self.assertTrue(ok)
        self.assertEqual(slot, 2)
        self.assertEqual(ht.size, 1)

        rec, _, _ = ht.search(160925733421)
        self.assertEqual(rec.name, "Aarav S.")
        self.assertEqual(rec.section, "CSE B3-A")

    def test_tombstone_reclamation_m7(self) -> None:
        ht = StudentHashTable(capacity=7)
        # 160925733421 % 7 == 5, 160925733428 % 7 == 5, 160925733435 % 7 == 5
        self.assertEqual(ht.insert(160925733421, "Aarav", "B3-F")[:2], (True, 5))
        self.assertEqual(ht.insert(160925733428, "Chitra", "B3-F")[:2], (True, 6))
        self.assertEqual(ht.insert(160925733435, "Danish", "B3-F")[:2], (True, 0))  # wraps around

        # Search 435 -> slot 0 in 3 probes
        rec, slot, probes = ht.search(160925733435)
        self.assertEqual((slot, probes), (0, 3))
        self.assertEqual(rec.name, "Danish")

        # Delete 428 -> slot 6 becomes TOMBSTONE
        self.assertEqual(ht.delete(160925733428)[:2], (True, 6))
        self.assertIs(ht.table[6], TOMBSTONE)

        # Search 435 past tombstone -> still slot 0
        rec, slot, _ = ht.search(160925733435)
        self.assertEqual(slot, 0)

        # Insert 442 (mod 7 == 5) -> reclaims TOMBSTONE at slot 6
        ok, slot, _ = ht.insert(160925733442, "Farhan", "B3-F")
        self.assertTrue(ok)
        self.assertEqual(slot, 6)

        # Search non-existent 499 (mod 7 == 6) -> checks 6, 0, stops at 1 (EMPTY)
        rec, slot, probes = ht.search(160925733499)
        self.assertIsNone(rec)
        self.assertEqual((slot, probes), (-1, 3))

    def test_table_full(self) -> None:
        ht = StudentHashTable(capacity=2)
        self.assertTrue(ht.insert(1, "S1", "B3-F")[0])
        self.assertTrue(ht.insert(2, "S2", "B3-F")[0])
        ok, slot, _ = ht.insert(3, "S3", "B3-F")
        self.assertFalse(ok)
        self.assertEqual(slot, -1)


if __name__ == "__main__":
    unittest.main()
