"""Optional PDF build entry point.

PDF generation is intentionally optional because print engines differ. Build the MkDocs
site first, then configure a reviewed print engine in your release environment.
"""
raise SystemExit("Optional PDF export is not configured; see ROADMAP.md.")

