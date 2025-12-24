from modules.passive.subdomains import SubdomainEnumerator


class ReconEngine:
    def __init__(self, args, logger):
        self.target = args.target
        self.args = args
        self.logger = logger
        self.output_dir = args.output

    def run(self):
        self.logger.info("=" * 60)
        self.logger.info(f"Starting ReconForge on target: {self.target}")
        self.logger.info("=" * 60)

        # Passive Recon
        if self.args.passive or self.args.full:
            self.logger.info("Starting passive reconnaissance")
            sub_enum = SubdomainEnumerator(
                target=self.target,
                output_dir=self.output_dir,
                logger=self.logger
            )
            sub_enum.run()

        # Placeholders for future stages
        if self.args.active:
            self.logger.info("Active reconnaissance module not implemented yet")

        if self.args.web:
            self.logger.info("Web reconnaissance module not implemented yet")

        self.logger.info("ReconForge execution completed")
