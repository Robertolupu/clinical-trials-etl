DO $$ BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'organization_class_enum') THEN
        CREATE TYPE organization_class_enum AS ENUM (
            'FED', 'INDIV', 'INDUSTRY', 'NETWORK', 'NIH', 'OTHER', 'OTHER_GOV', 'UNKNOWN'
        );
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'responsible_party_enum') THEN
        CREATE TYPE responsible_party_enum AS ENUM (
            'PRINCIPAL_INVESTIGATOR', 'SPONSOR', 'SPONSOR_INVESTIGATOR', 'UNKNOWN'
        );
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'overall_status_enum') THEN
        CREATE TYPE overall_status_enum AS ENUM (
            'ACTIVE_NOT_RECRUITING', 'APPROVED_FOR_MARKETING', 'AVAILABLE', 'COMPLETED', 'ENROLLING_BY_INVITATION', 'NO_LONGER_AVAILABLE', 'NOT_YET_RECRUITING', 'RECRUITING', 'SUSPENDED', 'TEMPORARILY_NOT_AVAILABLE', 'TERMINATED', 'UNKNOWN', 'WITHDRAWN', 'WITHHELD'
        );
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'standard_age_enum') THEN
        CREATE TYPE standard_age_enum AS ENUM (
            'ADULT', 'CHILD', 'OLDER', 'UNKNOWN'
        );
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'primary_purpose_enum') THEN
        CREATE TYPE primary_purpose_enum AS ENUM (
            'BASIC_SCIENCE', 'DEVICE_FEASIBILITY', 'DIAGNOSTIC', 'ECT', 'HEALTH_SERVICES_RESEARCH', 'OTHER', 'PREVENTION', 'SCREENING', 'SUPPORTIVE_CARE', 'TREATMENT', 'UNKNOWN'
        );
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'study_type_enum') THEN
        CREATE TYPE study_type_enum AS ENUM (
            'EXPANDED_ACCESS', 'INTERVENTIONAL', 'OBSERVATIONAL', 'UNKNOWN'
        );
    END IF;
    IF NOT EXISTS (SELECT 1 FROM pg_type WHERE typname = 'phases_enum') THEN
        CREATE TYPE phases_enum AS ENUM (
            'EARLY_PHASE1', 'PHASE1', 'PHASE1-2', 'PHASE2', 'PHASE2-3', 'PHASE3', 'PHASE4', 'UNKNOWN'
        );
    END IF;
END$$;