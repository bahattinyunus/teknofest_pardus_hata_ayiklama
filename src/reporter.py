# src/reporter.py
import datetime
import os
import json

class ParsReporter:
    def __init__(self, config_path="config/pars.conf"):
        self.report_data = {
            "timestamp": str(datetime.datetime.now()),
            "modules": {}
        }
        self.config_path = config_path
        self.output_dir = "reports" # Default fallback
        self._load_config()

    def _load_config(self):
        try:
            if os.path.exists(self.config_path):
                with open(self.config_path, "r") as f:
                    conf = json.load(f)
                    self.output_dir = conf.get("system", {}).get("report_output_dir", "reports")
        except Exception:
            pass # Use default

    def add_result(self, module_name, findings):
        self.report_data["modules"][module_name] = findings

    def generate_report(self):
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        
        filename = f"pars_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("="*60 + "\n")
            f.write(f" PARS-ANALIZ SYSTEM REPORT\n")
            f.write(f" Date: {self.report_data['timestamp']}\n")
            f.write("="*60 + "\n\n")
            
            for module, findings in self.report_data["modules"].items():
                f.write(f"--- [ {module} ] ---\n")
                for item in findings:
                    f.write(f" > {item}\n")
                f.write("\n")
            
            f.write("="*60 + "\n")
            f.write(" End of Report.\n")
            
        return filepath
