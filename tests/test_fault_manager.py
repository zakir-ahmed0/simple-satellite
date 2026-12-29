import unittest
from unittest import result
from src.fault_manager import FaultManager


class TestFaultManager(unittest.TestCase):

    def test_register_fault(self):
        # Arrange
        manager = FaultManager()

        # Act
        manager.register_fault(
            "SAT-001",
            "LOW_BATTERY",
            "CRITICAL",
            "Battery level below 30%"
        )

        # Assert
        fault_key = ("SAT-001", "LOW_BATTERY")

        self.assertIn(fault_key, manager.active_faults)
        self.assertEqual(len(manager.fault_history), 1)
        self.assertEqual(
            manager.active_faults[fault_key]["status"],
            "ACTIVE"
        )


    def test_duplicate_fault_registration(self):
        # Arrange
        manager = FaultManager()

        #Act
        manager.register_fault(
            "SAT-001",
            "LOW_BATTERY",
            "CRITICAL",
            "Battery level below 30%"
        )

        # Act (register the same fault again)
        manager.register_fault(
            "SAT-001",
            "LOW_BATTERY",
            "CRITICAL",
            "Battery level below 30%"
        )

        # Assert
        fault_key = ("SAT-001", "LOW_BATTERY")
        self.assertIn(fault_key, manager.active_faults)
        self.assertEqual(len(manager.fault_history), 1)  # Should have 1 entry in history


    def test_resolve_fault(self):
        # Arrange
        manager = FaultManager()
        manager.register_fault(
            "SAT-001",
            "LOW_BATTERY",
            "CRITICAL",
            "Battery level below 30%"
        )

        # Act
        manager.resolve_fault("SAT-001", "LOW_BATTERY")

        # Assert
        fault_key = ("SAT-001", "LOW_BATTERY")

        self.assertNotIn(fault_key, manager.active_faults)
        self.assertEqual(len(manager.fault_history), 1)
        self.assertEqual(manager.fault_history[0]["status"], "RESOLVED")
        self.assertIsNotNone(manager.fault_history[0]["resolved_at"])

    def test_resolve_nonexistent_fault(self):
        # Arrange
        manager = FaultManager()

        # Act
        result = manager.resolve_fault("SAT-001", "LOW_BATTERY")

        # Assert
        fault_key = ("SAT-001", "LOW_BATTERY")
        self.assertFalse(result)
        self.assertNotIn(fault_key, manager.active_faults)
        self.assertEqual(len(manager.fault_history), 0)
    
if __name__ == "__main__":
    unittest.main()