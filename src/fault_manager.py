from datetime import datetime, timezone

class FaultManager:
    
    def __init__(self):
        self.active_faults = {}
        self.fault_history = []

    def register_fault(self, satellite_id, fault_code, severity, description):
       fault_key = (satellite_id, fault_code)

       if fault_key in self.active_faults:
           existing_record = self.active_faults[fault_key]
           existing_record["last_seen"] = self._get_timestamp()
           return existing_record

       timestamp = self._get_timestamp()
       
       fault_record = {
           "satellite_id" : satellite_id,
           "fault_code" : fault_code,
           "severity": severity,
           "description": description,
           "first_seen": timestamp,
           "last_seen": timestamp,
           "status": "ACTIVE",
           "resolved_at": None,

        }
       self.active_faults[fault_key] = fault_record
       self.fault_history.append(fault_record)
       
       return fault_record


    def _get_timestamp(self):
        return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


    def resolve_fault(self, satellite_id, fault_code):
            fault_key = (satellite_id, fault_code)

            if fault_key in self.active_faults:
                fault_record = self.active_faults[fault_key]
                fault_record["status"] = "RESOLVED"
                fault_record["resolved_at"] = self._get_timestamp()
                
                del self.active_faults[fault_key]
                return True
            
            return False

    