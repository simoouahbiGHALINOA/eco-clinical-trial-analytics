# Architecture

## Scope

A Python starter that calculates enrollment, completion, and reported-event rates from supplied aggregate counts. It does not process patient records or make clinical conclusions.

## Design

The starter keeps domain logic in a small library and exposes a deterministic command-line example. Inputs and validation are explicit; no external service or credential is required.

## Production considerations

Before adapting this prototype for production, define persistence, authentication, observability, operational limits, threat model, and integration tests for the target environment.
