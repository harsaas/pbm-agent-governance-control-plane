from presidio_analyzer import AnalyzerEngine
from presidio_anonymizer import AnonymizerEngine

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

PHI_ENTITIES = [
    "PERSON",
    "US_SSN",
    "PHONE_NUMBER",
    "EMAIL_ADDRESS",
    "DATE_TIME",
    "MEDICAL_LICENSE",
]

def redact_phi(text: str) -> tuple[str, list[str]]:
    """Detect and redact HIPAA identifiers from text payloads before LLM ingestion."""
    results = analyzer.analyze(text=text, entities=PHI_ENTITIES, language="en")
    detected_types = sorted({r.entity_type for r in results})
    anonymized = anonymizer.anonymize(text=text, analyzer_results=results)
    return anonymized.text, detected_types