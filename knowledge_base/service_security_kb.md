# Open TCP port: inventory, not a vulnerability
A successful TCP connection establishes reachability for one allowlisted endpoint at the time of the scan. It does not establish a product, version, exploitable condition, or CVE. Review whether the service is needed and restrict unnecessary exposure. Classification: informational inventory; no automatic CWE or CVE mapping. Source: NIST SP 800-123, Guide to General Server Security, https://csrc.nist.gov/pubs/sp/800/123/final (checked 2026-11-30).

# Service banner: identity is unverified
A service_banner finding records an unsolicited greeting, which may be customized or misleading. Empty greetings and banner_unavailable results do not establish an absent service. Record the exact greeting; independently confirm installed software and configuration before consulting a vendor advisory. No CVE is established by a banner alone. This is a project evidence-handling rule, not a vulnerability advisory.

# Anonymous FTP enabled: accepted authentication only
An anonymous_ftp_enabled finding establishes that the server accepted the anonymous login. It does not establish readable sensitive files, write access, or a CVE: this scanner performs no directory listing or file transfer. Anonymous FTP can be intentional. Review the intended access policy and disable anonymous access when unnecessary; otherwise isolate public data and restrict permissions. RFC 2577 section 9 discusses anonymous FTP and restricting access. Source: https://www.rfc-editor.org/rfc/rfc2577 (checked 2026-11-30). Classification: configuration review; classify unintended access only after checking policy.

# Anonymous FTP denied and FTP unavailable: distinguish outcomes
anonymous_ftp_denied means the attempted anonymous login was refused; it is not proof that every other access path is secure. ftp_unavailable means the check could not complete, including network, greeting, or protocol errors. closed_or_filtered likewise reports an unsuccessful connection without distinguishing firewall filtering from service absence. These are project measurement definitions; keep them separate from vulnerabilities and do not invent advisory mappings.
