
# implement data Base
# implement utils too

from datetime import datetime
from typing import List, Literal

from pydantic import BaseModel, Field

# =========================
# Enums / Literal Types
# =========================

CoverageType = Literal["public", "private", "uninsured"]
ConsentStatus = Literal["granted", "refused", "deferred"]
RegistrationStatus = Literal["pending", "complete", "flagged"]
FacilityType = Literal["primary_care", "secondary_care", "tertiary_care"]
TriageLevel = Literal["low", "medium", "high", "critical"]
CreatedBy = Literal["patient", "clerk", "system", "agent"]
VisitType = Literal["opd", "emergency", "referral"]


# =========================
# Supporting Models
# =========================

class Demographics(BaseModel):
    name: str = Field(
        ...,
        description="Full legal or preferred name of the patient"
    )
    age: int = Field(
        ...,
        description="Age of the patient in completed years"
    )
    gender: str = Field(
        ...,
        description="Self-identified gender of the patient"
    )
    contact: str | None = Field(
        default=None,
        description="Primary contact information such as phone number or email address"
    )


# =========================
# Core Registration Model
# =========================

class PatientRegistration(BaseModel):
    patient_id: str = Field(
        ...,
        description="Unique identifier assigned to the patient across the healthcare system"
    )

    demographics: Demographics = Field(
        ...,
        description="Demographic and basic personal details of the patient"
    )

    coverage_type: CoverageType = Field(
        default="uninsured",
        description="Type of health coverage or insurance associated with the patient"
    )

    facility_id: str = Field(
        ...,
        description="Identifier of the healthcare facility where the registration is performed"
    )

    provider_id: str | None = Field(
        default=None,
        description="Identifier of the healthcare provider assigned to the patient, if known at registration time"
    )

    visit_type: VisitType = Field(
        default="opd",
        description="Nature of the patient visit, such as outpatient, emergency, or referral"
    )

    triage_level: TriageLevel | None = Field(
        default=None,
        description="Clinical priority level assigned during triage assessment"
    )

    queue_position: int | None = Field(
        default=None,
        description="Position of the patient in the service queue within the facility"
    )

    registration_status: RegistrationStatus = Field(
        default="pending",
        description="Current state of the patient registration workflow"
    )

    consent_status: ConsentStatus = Field(
        default="deferred",
        description="Overall consent decision provided by the patient at registration time"
    )

    consent_scope: List[str] = Field(
        default_factory=list,
        description="Specific purposes for which the patient has granted consent, such as care, billing, or research"
    )

    data_quality_flags: List[str] = Field(
        default_factory=list,
        description="Indicators of detected data issues such as missing, inconsistent, or invalid fields"
    )

    requires_manual_review: bool = Field(
        default=False,
        description="Indicates whether the registration requires manual verification by healthcare staff"
    )

    registered_at: datetime = Field(
        ...,
        description="Timestamp indicating when the registration record was initially created"
    )

    last_updated_at: datetime = Field(
        ...,
        description="Timestamp indicating when the registration record was last modified"
    )

    created_by: CreatedBy = Field(
        default="system",
        description="Actor or system responsible for creating the registration record"
    )


# =========================
# Additional Domain Models
# =========================

class Patient(BaseModel):
    patient_id: str = Field(
        ...,
        description="Unique identifier for the patient"
    )
    name: str = Field(
        ...,
        description="Name of the patient"
    )
    age: int = Field(
        ...,
        description="Age of the patient"
    )
    gender: str = Field(
        ...,
        description="Gender of the patient"
    )
    coverage_type: CoverageType = Field(
        ...,
        description="Type of insurance or health coverage"
    )
    consent_status: ConsentStatus = Field(
        ...,
        description="Consent status for treatment"
    )
    registration_status: RegistrationStatus = Field(
        ...,
        description="Current registration status of the patient"
    )
    facility_assignments: List[str] = Field(
        default_factory=list,
        description="List of facility IDs where the patient is registered or receives care"
    )
    visit_history: List[str] = Field(
        default_factory=list,
        description="List of visit IDs representing the patient's healthcare encounters"
    )


class Coverage(BaseModel):
    coverage_id: str = Field(
        ...,
        description="Unique identifier for the coverage record"
    )
    provider: str = Field(
        ...,
        description="Name of the insurance or coverage provider"
    )
    policy_number: str = Field(
        ...,
        description="Policy or membership number associated with the coverage"
    )
    coverage_type: CoverageType = Field(
        ...,
        description="Type of coverage (public, private, or uninsured)"
    )
    validation_status: Literal["valid", "expired", "invalid"] = Field(
        ...,
        description="Current validation status of the coverage"
    )
    expiration_date: datetime = Field(
        ...,
        description="Date when the coverage expires or requires renewal"
    )
    covered_services: List[str] = Field(
        default_factory=list,
        description="List of healthcare services covered under this plan"
    )


class Consent(BaseModel):
    consent_id: str = Field(
        ...,
        description="Unique identifier for the consent record"
    )
    patient_id: str = Field(
        ...,
        description="Identifier of the patient providing consent"
    )
    consent_status: ConsentStatus = Field(
        ...,
        description="Status of the consent decision"
    )
    consent_type: str = Field(
        ...,
        description="Type of consent (e.g., treatment, data sharing, research)"
    )
    timestamp: datetime = Field(
        ...,
        description="Timestamp when consent was recorded"
    )
    scope_of_consent: List[str] = Field(
        default_factory=list,
        description="Specific scope and limitations of the granted consent"
    )


class Facility(BaseModel):
    facility_id: str = Field(
        ...,
        description="Unique identifier for the healthcare facility"
    )
    name: str = Field(
        ...,
        description="Name of the healthcare facility"
    )
    facility_type: FacilityType = Field(
        ...,
        description="Care tier of the facility such as primary, secondary, or tertiary"
    )
    location: str = Field(
        ...,
        description="Geographical or administrative location of the facility"
    )
    capacity_information: dict = Field(
        default_factory=dict,
        description="Information about facility capacity, including bed count, staff levels, and service capacity"
    )
    available_services: List[str] = Field(
        default_factory=list,
        description="List of healthcare services available at this facility"
    )


class Visit(BaseModel):
    visit_id: str = Field(
        ...,
        description="Unique identifier for the patient visit"
    )
    patient_id: str = Field(
        ...,
        description="Identifier of the patient receiving care"
    )
    facility_id: str = Field(
        ...,
        description="Identifier of the facility where the visit occurs"
    )
    visit_type: VisitType = Field(
        ...,
        description="Type of visit (opd, emergency, referral)"
    )
    triage_level: TriageLevel = Field(
        ...,
        description="Clinical priority level assigned during triage"
    )
    check_in_time: datetime = Field(
        ...,
        description="Timestamp when patient checked in for the visit"
    )
    status: Literal["scheduled", "in_progress", "completed", "cancelled"] = Field(
        default="scheduled",
        description="Current status of the visit"
    )
