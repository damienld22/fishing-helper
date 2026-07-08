#!/usr/bin/env python
from pydantic import BaseModel

from crewai.flow import Flow, listen, start

from fishing_helper.crews.fishing_helper_crew.fishing_helper_crew import kickoff_fishing_helper_crew


class ResearchState(BaseModel):
    species: str = ""
    report: str = ""


class FishingHelperFlow(Flow[ResearchState]):
    @start()
    def prepare_species(self, crewai_trigger_payload: dict | None = None):
        if crewai_trigger_payload:
            self.state.species = crewai_trigger_payload.get("species", "AI Agents")
        else:
            self.state.species = "brochet"
            print(f"Species: {self.state.species}")

    @listen(prepare_species)
    def run_research(self):
        result = kickoff_fishing_helper_crew(inputs={"species": self.state.species})
        self.state.report = result.raw
        print("Research crew finished.")

    @listen(run_research)
    def summarize(self):
        print(f"Report path: output/fish-{self.state.species}.md")


def kickoff():
    FishingHelperFlow().kickoff()


def plot():
    FishingHelperFlow().plot()

if __name__ == "__main__":
    kickoff()
