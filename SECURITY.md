\# Security Policy

\## Supported versions

Security fixes are applied to the latest code on the `main` branch.

\## Reporting a vulnerability

Please do not report vulnerabilities in public issues. When private vulnerability

reporting is enabled, use \*\*Report a vulnerability\*\* on the repository's

\[Security advisories page](https://github.com/dipakboyed/options-screener/security/advisories).

Include the affected version, steps to reproduce, and potential impact. If private

reporting is not available, contact the repository owner privately through their

GitHub profile. A repository administrator can enable private vulnerability

reporting in the code security settings.

\## Dependency security

Dependabot is configured for security updates to Python dependencies and GitHub

Actions. An administrator must enable the dependency graph, Dependabot alerts,

and Dependabot security updates in the repository's code security settings.

Dependabot opens pull requests for supported vulnerabilities with available

fixes; maintainers must review and merge them. Regular version-update pull

requests are disabled.

Python dependencies are specified as minimum versions without a lock file, so

installed versions can vary. Dependencies installed directly by workflow

commands are not covered by the Python manifest.



