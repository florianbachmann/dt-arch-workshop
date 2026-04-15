# Governance Decision on File-based application integration interface support (DDS)

| | |
|---|---|
| **Status** | FINAL |
| **Stakeholders** | Nathan Phipps, Laurent Donnay |
| **Outcome** | Migrate from CloudWalker to DDS (Datendrehscheibe) |
| **Due date** | 01.08.2024 |
| **Owner** | Artur Guschakowski |
| **Type** | ADR |
| **Comment** | Architecture decision about supporting DDS as the preferred service for file-based integration pattern. |

## Context and Problem Statement

Currently these are two major (functionally) overlapping services used for file-based data transfer: CloudWalker and Datendrehschreibe (DDS).

In order to move forward with a single sustainable solution, ADR is needed by various stakeholders to support final decision.

## Decision Drivers

- Based on standard protocol
- Solution is built on Cloud Native technology-stack
- Stable service operation in production by large user-base
- Covers existing customer use-cases
- Security compliance

## Considered Options

1. CloudWalker
2. Datendrehscheibe

## Decision Outcome

Chosen option 1: "Datendrehscheibe", because of its future-proof Golang based technology stack, which relies only on SFTP and already have large user-base in production and is stable in operation.

The only missing functionality of event handling via Horizon can be added to DDS with minimal cost.

## Consequences

As the most important consequence of this decision, preparing for the migration of existing CloudWalker users must be started.

Ensure operational stability and performance of DDS with the increasing load during and after migration.

## Pros and Cons of the Options

![diagram: As-is vs Could-be architecture comparing CloudWalker (TARDIS/Rover stack, ~190 users) and DDS (SFTP-based, ~1230 users) with target state consolidating on DDS @ CaaS/AWS](placeholder)

### CloudWalker

#### Pros

- Supports TARDIS declarative approach
- Integrated with Horizon
- 190 active users
- Currently handles 5GB data on avg per day

#### Cons

- HTTP only (based on https://tus.io)
- Java-based development

### Datendrehscheibe

#### Pros

- Golang-based technology stack
- 1230 active users
- SFTP (https://github.com/drakkan/sftpgo)
- 162GB avg transfer per day

#### Cons

- No Horizon integration
- No HTTP API exist

## Links and Supplementary data

- CloudWalker current architecture

  ![diagram: CloudWalker flow — publisher → fileSender client → Stargate → CloudWalker (cloud storage e.g. S3) → fileReceiver client → consumer, with Horizon notifications](placeholder)

- DDS features

  ![diagram: DDS SFTP push/pull patterns plus in-memory transport, server-side encryption, client-side encryption features](placeholder)

- Migration plan

  ![diagram: Possible migration — publisher → fileSender client (sftp) → DDS@CaaS → fileReceiver client (sftp) → consumer](placeholder)

## Review History

- 2024. 05. 04. Reviewed and confirmed by Architecture Leadership Team
