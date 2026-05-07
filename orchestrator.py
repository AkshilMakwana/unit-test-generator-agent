"""Coordinate the full Project 3 multi-agent testing pipeline."""

from agent_analyzer import AnalyzerAgent  # Import Agent 1 so files can be analyzed into data profiles.
from agent_generator import GeneratorAgent  # Import Agent 2 so pytest files can be generated from profiles.
from agent_pdf_reader import PDFReaderAgent  # Import the PDF reader so optional business rules can be extracted.
from agent_reporter import ReporterAgent  # Import Agent 4 so final reports can be created from all results.
from agent_runner import RunnerAgent  # Import Agent 3 so generated pytest files can be executed.
from system_logger import SystemLogger  # Import the shared logger so orchestration steps are traceable.


class Orchestrator:
    """Brain of the multi-agent system that runs every agent in order."""

    def __init__(self) -> None:
        """Create every agent needed for the pipeline."""
        self.analyzer = AnalyzerAgent()  # Create the analyzer agent for CSV/XLS profiling.
        self.generator = GeneratorAgent()  # Create the generator agent for pytest creation.
        self.runner = RunnerAgent()  # Create the runner agent for pytest execution.
        self.reporter = ReporterAgent()  # Create the reporter agent for final report generation.
        self.pdf_reader = PDFReaderAgent()  # Create the PDF reader agent for optional requirements documents.
        self.logger = SystemLogger()  # Create the orchestrator logger for pipeline-level events.

    def run(self, file_path, pdf_path=None):
        """Run the full analyzer, PDF reader, generator, runner, and reporter pipeline."""
        self.logger.log(  # Log that the full pipeline is starting for the requested dataset.
            "orchestrator",
            "start_pipeline",
            "STARTED",
            f"Orchestrator starting pipeline for {file_path}",
        )

        try:  # Guard Step 1 so an analyzer crash becomes a graceful pipeline failure.
            data_profile = self.analyzer.run(file_path)  # STEP 1: Analyze the CSV or XLS file.
        except Exception as error:  # Catch unexpected analyzer exceptions raised during chaos testing or real runs.
            self.logger.log_error(  # Log the analyzer crash as a Step 1 pipeline failure.
                "orchestrator",
                "step_1_analysis",
                f"Pipeline failed at Step 1 - Analysis: {error}",
            )
            return None  # Return None because the pipeline cannot continue without a data profile.

        if data_profile is None:  # Stop if the analyzer could not produce a data profile.
            self.logger.log_error(  # Log the Step 1 pipeline failure.
                "orchestrator",
                "step_1_analysis",
                "Pipeline failed at Step 1 - Analysis",
            )
            return None  # Return None because the pipeline cannot continue without a data profile.

        self.logger.log("orchestrator", "step_1_analysis", "SUCCESS", "Step 1 complete")  # Log Step 1 completion.

        if pdf_path is None:  # STEP 2: Skip PDF reading when no optional PDF path was provided.
            pdf_rules = None  # Store no PDF rules so the generator uses only analyzer metadata.
            self.logger.log(  # Log that the optional PDF step was intentionally skipped.
                "orchestrator",
                "step_2_pdf",
                "SKIPPED",
                "Step 2 skipped - no PDF provided",
            )
        else:  # STEP 2: Read the optional PDF requirements document when a path is provided.
            try:  # Guard Step 2 so a PDF reader crash only disables optional PDF rules.
                pdf_result = self.pdf_reader.run(pdf_path)  # Run the PDF reader agent on the provided PDF file.
            except Exception as error:  # Catch unexpected PDF reader exceptions without stopping the whole pipeline.
                pdf_result = None  # Treat the crash like a failed optional PDF extraction.
                self.logger.log(  # Log a warning because PDF rules are optional for the pipeline.
                    "orchestrator",
                    "step_2_pdf",
                    "WARNING",
                    f"Step 2 warning - PDF reader crashed, continuing without PDF rules: {error}",
                )

            if pdf_result is None:  # Continue gracefully when PDF reading fails.
                pdf_rules = None  # Clear PDF rules because no text could be extracted.
                self.logger.log(  # Log a warning while allowing the rest of the pipeline to continue.
                    "orchestrator",
                    "step_2_pdf",
                    "WARNING",
                    "Step 2 warning - PDF reading failed, continuing without PDF rules",
                )
            else:  # Handle successful PDF extraction.
                pdf_rules = pdf_result["extracted_text"]  # Use the extracted PDF text as additional generator rules.
                self.logger.log("orchestrator", "step_2_pdf", "SUCCESS", "Step 2 complete")  # Log Step 2 completion.

        try:  # Guard Step 3 so a generator crash becomes a graceful pipeline failure.
            generator_result = self.generator.run(data_profile, pdf_rules)  # STEP 3: Generate pytest tests from the profile.
        except Exception as error:  # Catch unexpected generator exceptions raised during chaos testing or real runs.
            self.logger.log_error(  # Log the generator crash as a Step 3 pipeline failure.
                "orchestrator",
                "step_3_generation",
                f"Pipeline failed at Step 3 - Test Generation: {error}",
            )
            return None  # Return None because the pipeline cannot continue without a generated test file.

        if generator_result is None:  # Stop if tests could not be generated.
            self.logger.log_error(  # Log the Step 3 pipeline failure.
                "orchestrator",
                "step_3_generation",
                "Pipeline failed at Step 3 - Test Generation",
            )
            return None  # Return None because the pipeline cannot continue without a generated test file.

        self.logger.log("orchestrator", "step_3_generation", "SUCCESS", "Step 3 complete")  # Log Step 3 completion.
        try:  # Guard Step 4 so a runner crash becomes a graceful pipeline failure.
            runner_result = self.runner.run(generator_result["test_file_path"])  # STEP 4: Run the generated pytest file.
        except Exception as error:  # Catch unexpected runner exceptions raised during chaos testing or real runs.
            self.logger.log_error(  # Log the runner crash as a Step 4 pipeline failure.
                "orchestrator",
                "step_4_execution",
                f"Pipeline failed at Step 4 - Test Execution: {error}",
            )
            return None  # Return None because the pipeline cannot report without runner results.

        if runner_result is None:  # Stop if pytest execution did not return a result.
            self.logger.log_error(  # Log the Step 4 pipeline failure.
                "orchestrator",
                "step_4_execution",
                "Pipeline failed at Step 4 - Test Execution",
            )
            return None  # Return None because the pipeline cannot report without runner results.

        self.logger.log("orchestrator", "step_4_execution", "SUCCESS", "Step 4 complete")  # Log Step 4 completion.
        try:  # Guard Step 5 so a reporter crash becomes a graceful pipeline failure.
            final_report = self.reporter.run(data_profile, generator_result, runner_result)  # STEP 5: Build the final report.
        except Exception as error:  # Catch unexpected reporter exceptions raised during chaos testing or real runs.
            self.logger.log_error(  # Log the reporter crash as a Step 5 pipeline failure.
                "orchestrator",
                "step_5_reporting",
                f"Pipeline failed at Step 5 - Reporting: {error}",
            )
            return None  # Return None because no final report is available.

        if final_report is None:  # Stop if report generation failed.
            self.logger.log_error(  # Log the Step 5 pipeline failure.
                "orchestrator",
                "step_5_reporting",
                "Pipeline failed at Step 5 - Reporting",
            )
            return None  # Return None because no final report is available.

        self.logger.log("orchestrator", "step_5_reporting", "SUCCESS", "Step 5 complete")  # Log Step 5 completion.
        print("==========================================")  # Print the top orchestrator summary border.
        print("ORCHESTRATOR PIPELINE COMPLETE")  # Print the orchestrator completion title.
        print("==========================================")  # Print the title separator border.
        print(f"File processed  : {final_report['file_analyzed']}")  # Print which data file was processed.
        print("Steps completed : 5/5")  # Print that all five orchestrator steps completed.
        print(f"Overall status  : {final_report['overall_status']}")  # Print the final report status.
        print(f"Pass rate       : {final_report['pass_rate']}%")  # Print the final pass rate.
        print(f"Cost            : ${final_report['cost']:.4f}")  # Print the final generation cost.
        print("==========================================")  # Print the bottom orchestrator summary border.
        return final_report  # Return the final report dictionary to the caller.


if __name__ == "__main__":  # Run this pipeline test only when the file is executed directly.
    orchestrator = Orchestrator()  # Create the orchestrator with all five agents.
    orchestrator.run("sample_sales.csv")  # Run the pipeline on the sample sales CSV without a PDF.
    print("Pipeline complete")  # Print the requested final demo message.
