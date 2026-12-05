# GitLab and Jenkins delivery

## Per-module checkpoint

1. Capture the requirement IDs, branch base, module contract, intended change and affected tests. Use the configured GitLab remote and a branch named `agent/<module>/<work-id>`. Confirm the fetch and push URLs when bootstrapping the checkout. Store access in the platform credential manager.
2. Finish the local gates for the module. Include the evidence, configuration changes and migration or rollback implications in the module handoff. Keep blocked and skipped checks visible. If a required check fails, fix it and repeat the affected gates before checkpointing.
3. Review the staged diff for scope and leaked secrets. Commit only the completed module. Run the following once the remote and branch have been configured. Check the feature branch exists at the expected SHA before marking the push complete.

   ~~~bash
   git status --short
   git diff --cached --check
   git log -1 --oneline
   git push -u origin HEAD
   git ls-remote --exit-code origin "refs/heads/$(git branch --show-current)"
   ~~~

4. Open or update the merge request against the configured integration branch. Include requirement IDs, verified SHA, test and CI links, changes needing approval, and rollback notes. Maintain one merge request per independently releasable module where practical. A push verifies delivery of the commit. Merge, staging deploy and production promotion each have separate states.
5. Protect the integration and `staging` branches. Require successful checks for the final commit before merging. Keep branch updates non-destructive. If the branch diverges, preserve both histories and resolve against the current base. Agent automation must respect project merge approvals.

## Jenkins topology

| Job | Source | Access | Result |
|---|---|---|---|
| Validation | GitLab feature branches and merge requests, including proposed changes where authorized | Isolated disposable build runner and narrowly scoped repository access. Deployment agents, signing keys and staging and production credentials are inaccessible from this job. | Test evidence and GitLab commit status |
| Staging release | Protected `staging` branch only, with a trusted checkout of that branch | Restricted runner, registry access and staging-only deployment permission | Automatic staging rollout and smoke verification after a trusted branch event |
| Production promotion | Policy pending | Separate production job and credentials when approved | Versioned promotion of a previously verified artifact by immutable digest |

Configure filters and authorization in Jenkins outside the repository. A branch test or environment-variable condition in a Jenkinsfile is routing logic. Restrict the trusted runner and its credentials to the staging job with enforceable scheduling and credential isolation. Use separate controllers or rigorously isolated runner pools if the installation cannot enforce that boundary. Configure GitLab webhooks through the authorized Jenkins and GitLab administrators, and scope source and status tokens to the required project operations. Confirm the actual branch names instead of renaming a live branch.

## Jenkinsfile template integration

- Use a pinned Jenkins controller and compatible Pipeline, Git and GitLab Branch Source components selected for the actual installation. Run `templates/Jenkinsfile` through the controller's declarative validation after real job configuration. The supplied file defaults to no staging deployment.
- Register `yolda-ci-isolated` for validation. Register `yolda-staging-trusted` only in the restricted staging job context. Set `YOLDA_DEPLOY_STAGING=true` there after verifying its SCM source is protected, job permissions are restricted and credentials are bootstrap-tested. Keep those labels when copying the template or update the template to match infrastructure.
- Implement `./ci/verify` as a versioned executable command. It must fail if a required test suite, contract or static security check fails or cannot run. Emit sanitized JUnit results beneath `ci-artifacts/junit/` and supporting reports under `ci-artifacts/`. Connect the actual project package managers, database services, tests, scanners and integration commands when the repository is known. A missing script fails the template deliberately.
- Implement `./ci/staging-release` as a versioned executable command. Recheck the resolved SHA and trusted deployment target, build or resolve immutable image digests, run approved migrations, roll out, smoke-test and record SHA, image digests and final outcome in `ci-artifacts/deployment.json`. Certain schema migrations require an explicit forward repair plan. Roll back the application only where the resulting schema remains compatible. On failed smoke checks, report the failure even after successful rollback. Use a single-writer lock for the staging environment if other jobs can deploy to it.
- Publish staging status to GitLab for the corresponding SHA. Record artifact coordinates or deployment references and keep service logs and secrets outside archived evidence.

## Verification and recovery

| Scenario | Expected behavior |
|---|---|
| Push valid branch commit | Validation runs and reports the resulting commit status |
| Merge request changes its Jenkinsfile | Validation executes with isolated access. Staging deploy remains inaccessible. |
| Tests or scans fail | Commit status fails, merge rules hold the branch, and deployment does not proceed |
| Protected staging event | Validation precedes deployment. Report includes SHA, digests and smoke results. |
| Duplicate webhook | Same-source operations are serialized and the deploy script handles an already-deployed digest |
| Rollout fails | Preserve the last known good digest and follow the schema-compatible rollback or forward-repair plan |

## Required connection information

- Exact GitLab repository URL and default or integration branch, Jenkins endpoint and access provision, and staging branch mapping.
- Registry endpoint and namespaces, staging target, rollout mechanism and secret credential IDs registered by the team.
- Production target, release authority and promotion rules when production is in scope.

## References

- [Jenkins Pipeline as Code](https://www.jenkins.io/doc/book/pipeline/pipeline-as-code/)
- [Jenkins credential security for Multibranch jobs](https://www.jenkins.io/doc/book/security/securing-org-folders-and-multibranch-pipelines/)
- [Jenkins Multibranch SCM options](https://www.jenkins.io/doc/pipeline/steps/params/multibranch/)
