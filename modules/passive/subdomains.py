import subprocess
import json
import os


class SubdomainEnumerator:
    def __init__(self, target, output_dir, logger):
        self.target = target
        self.output_dir = output_dir
        self.logger = logger
        self.results = set()

    def _run_command(self, command):
        try:
            process = subprocess.run(
                command,
                stdout=subprocess.PIPE,
                stderr=subprocess.DEVNULL,
                text=True,
                shell=True
            )
            return process.stdout.splitlines()
        except Exception as e:
            self.logger.error(f"Command failed: {e}")
            return []

    def run_amass(self):
        self.logger.info("Running Amass (passive)")
        cmd = f"amass enum -passive -d {self.target}"
        self.results.update(self._run_command(cmd))

    def run_subfinder(self):
        self.logger.info("Running Subfinder")
        cmd = f"subfinder -silent -d {self.target}"
        self.results.update(self._run_command(cmd))

    def run_assetfinder(self):
        self.logger.info("Running Assetfinder")
        cmd = f"assetfinder --subs-only {self.target}"
        self.results.update(self._run_command(cmd))

    def save_results(self):
        os.makedirs(self.output_dir, exist_ok=True)
        output_file = os.path.join(self.output_dir, "passive_subdomains.json")

        data = {
            "target": self.target,
            "count": len(self.results),
            "subdomains": sorted(self.results)
        }

        with open(output_file, "w") as f:
            json.dump(data, f, indent=4)

        self.logger.info(f"Saved {len(self.results)} subdomains to {output_file}")

    def run(self):
        self.run_amass()
        self.run_subfinder()
        self.run_assetfinder()
        self.save_results()
