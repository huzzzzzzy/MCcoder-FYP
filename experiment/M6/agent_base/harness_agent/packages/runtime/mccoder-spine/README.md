# MCCoder spine

Composes the existing session, prompt, tool, Agent loop, retry and invariant services. Providers, persistence, compaction and experiment tools are selected by the deployment. No shell, skills, jobs, goals, titles or workspace instructions are installed. Model-visible prompts and tool ordering are forwarded unchanged.

## Model Experience

The deployment supplies persona and tool ordering. This composition adds no model-visible instructions or tools of its own. It retains the original prompt, tool and Agent loop services, token accounting, provider retry and service invariants.

#### KV Cache effect

No additional prompt prefix is introduced. The provider adapter and deployment keep ownership of caching and reasoning settings.

## Known Limitations and Deferred Work

This package is private to the two MCCoder lite deployments. It does not provide UI, profiles, skill/job/goal tools or child Agent execution. No runtime invariant is added because the package owns no independent event stream or mutable state; the invariant companion reserves ownership and the service companions validate their domains.
