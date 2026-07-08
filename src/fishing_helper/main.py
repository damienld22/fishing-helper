#!/usr/bin/env python
from pathlib import Path

from pydantic import BaseModel

from crewai.flow import Flow, listen, start

from fishing_helper.crews.content_crew.content_crew import ContentCrew


class ContentState(BaseModel):


class FishingHelperFlow(Flow[ContentState]):


def kickoff():
    content_flow = FishingHelperFlow()
    content_flow.kickoff()


def plot():
    content_flow = FishingHelperFlow()
    content_flow.plot()

if __name__ == "__main__":
    kickoff()
