# GitHub branch protection trial

This repository contains a synthetic order processor for testing pull request admission. Some proposals intentionally contain defects. No proposal is intended for merge.

Each input line contains an uppercase ASCII order ID and a decimal quantity from 1 through 10. Leading zeros are allowed. A valid ID is accepted once. Later valid submissions for that ID are duplicates. Invalid operations never reserve IDs. Print one result per line and exit with status 1 if any operation was invalid.

The external verifier is operated separately during the test. A missing check should block admission.
