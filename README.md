# Fishing Helper

## Introduction

The goal of this project is to learn how to create application based on AI agents.
No AI generated code (to focus on learning) on the agent part.

The project is a "fishing assistant" that will have many knownledge and help me in my fishing sessions


## To do

- [x] Initialize project
- [x] Connect to LLM
- [x] Add researcher
- [x] Add "cost analyzer"
- [x] Add langtrace
- [ ] Add BDD (or other stuff) to store knowledge
- [ ] Add way to add knowledge from prompt
- [ ] Add way to add knowledge from reading PDF

## Commands

### Install packages

```bash
crewai install
```

### Start CrewAI flow

```bash
crewai run
```

## Access to traces

Go to `http://localhost:3000` to access to Langtrace.

> You need to start `docker-compose.yml`.

## Costs

Cost is displayed in logs.