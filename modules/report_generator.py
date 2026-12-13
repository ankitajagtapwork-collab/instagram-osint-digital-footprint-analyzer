from modules.pdf_report_generator import generate_pdf


def generate_report(investigation, folder="reports"):
    """Compatibility wrapper for the PDF report generator."""
    return generate_pdf(investigation, folder)


def create_report(investigation, folder="reports"):
    """Alternative function name for older project modules."""
    return generate_pdf(investigation, folder)
