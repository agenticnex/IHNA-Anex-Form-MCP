NURSING_SCHEMA =[
    {"name": "student_first_name", "type": "text", "required": True},
    {"name": "student_middle_name", "type": "text", "required": False},
    {"name": "student_last_name", "type": "text", "required": True},
    {"name": "date_of_birth", "type": "date", "required": True},
    {"name": "gender", "type": "select-one", "required": False, "options": [
        {"value": "1", "label": "Male"},
        {"value": "2", "label": "Female"},
        {"value": "3", "label": "Indeterminate/intersex/unspecified"}
    ]},
    {"name": "phone", "type": "tel", "required": True},
    {"name": "otherphone", "type": "tel", "required": False},
    {"name": "student_email", "type": "email", "required": True},
    {"name": "address_1", "type": "text", "required": True},
    {"name": "address_2", "type": "text", "required": True},
    {"name": "city", "type": "text", "required": True},
    {"name": "state", "type": "text", "required": True},
    {"name": "country", "type": "select-one", "required": True, "options": "COUNTRY_MAP"},
    {"name": "postcode", "type": "number", "required": True},
    {"name": "campus_type", "type": "select-one", "required": False, "options": []},
    {"name": "mode_of_delivery", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "Face-to-Face"},
        {"value": "3", "label": "Blended"}
    ]},
    {"name": "ihm_fee_help", "type": "select-one", "required": False, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ]},

    {"name": "next_of_kin_name", "type": "text", "required": True},
    {"name": "next_of_kin_relationship", "type": "text", "required": False},
    {"name": "next_of_kin_phone", "type": "tel", "required": True},
    {"name": "next_of_kin_email", "type": "email", "required": False},

    {"name": "reg_nurse", "type": "select-one", "required": True, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ]},
    {"name": "reg_nurse_country", "type": "text", "required": False, "depends_on": {"reg_nurse": "True"}},
    {"name": "nursing_reg_doc", "type": "file", "required": False, "depends_on": {"reg_nurse": "True"}},

    {"name": "any_reg_authority", "type": "select-one", "required": True, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ]},
    {"name": "any_reg_authority_name", "type": "text", "required": False, "depends_on": {"any_reg_authority": "True"}},

    {"name": "employment_status", "type": "select-one", "required": True, "options": [
        {"value": "Salaried", "label": "Employed"},
        {"value": "Unemployed", "label": "Unemployed"},
        {"value": "Self-Employed", "label": "Self-Employed"},
        {"value": "Retired", "label": "Retired"},
        {"value": "Student", "label": "Student"}
    ]},

    {"name": "country_of_birth", "type": "text", "required": True},
    {"name": "passport_number", "type": "text", "required": True},
    {"name": "nationality", "type": "text", "required": True},
    {"name": "aborginal", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "No"},
        {"value": "2", "label": "Aboriginal"},
        {"value": "3", "label": "Torres Strait Islander"}
    ]},
    {"name": "rpl", "type": "select-one", "required": True, "options": [
        {"value": "False", "label": "No"},
        {"value": "True", "label": "Yes"}
    ]},
    {"name": "usi_status", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "Create your own USI"},
        {"value": "2", "label": "Hold Valid USI"}
    ]},
    {"name": "usi_number", "type": "text", "required": False},

    {"name": "address_proof", "type": "file", "required": True},
    {"name": "photoid_doc", "type": "file", "required": True},
    {"name": "medicare_doc", "type": "file", "required": True},
    {"name": "visa_doc", "type": "file", "required": False},
    {"name": "coe_doc", "type": "file", "required": False},

    {"name": "qualifications-0-qualification", "type": "select-one", "required": False, "options": [
        {"value": "1", "label": "Completion of Bachelor"},
        {"value": "2", "label": "Completed 3 years of Diploma after year 12"},
        {"value": "3", "label": "Other"}
    ]},
    {"name": "qualifications-0-other", "type": "text", "required": False},
    {"name": "qualifications-0-certificate_type", "type": "text", "required": False},
    {"name": "qualifications-0-start_date", "type": "date", "required": False},
    {"name": "qualifications-0-completion_date", "type": "date", "required": False},
    {"name": "qualifications-0-institution", "type": "text", "required": False},
    {"name": "qualifications-0-country", "type": "text", "required": False},
    {"name": "qualifications-0-language_of_instruction", "type": "text", "required": False},
    {"name": "qualifications-0-qualification_doc", "type": "file", "required": False},

    {"name": "experiences-0-company", "type": "text", "required": False},
    {"name": "experiences-0-position", "type": "text", "required": False},
    {"name": "experiences-0-start_date", "type": "date", "required": False},
    {"name": "experiences-0-completion_date", "type": "date", "required": False},
    {"name": "experiences-0-description", "type": "textarea", "required": False},
    {"name": "experiences-0-experience_doc", "type": "file", "required": False},

    {"name": "marketing_declaration", "type": "checkbox", "required": False},
    {"name": "student_bro_dec", "type": "checkbox", "required": True},
    {"name": "policy_dec", "type": "checkbox", "required": True},
    {"name": "usi_policy", "type": "checkbox", "required": True},
    {"name": "verify_policy", "type": "checkbox", "required": True}
]

SOCIAL_WORK_SCHEMA =[
    {"name": "student_first_name", "type": "text", "required": True},
    {"name": "student_middle_name", "type": "text", "required": False},
    {"name": "student_last_name", "type": "text", "required": True},
    {"name": "date_of_birth", "type": "date", "required": True},
    {"name": "gender", "type": "select-one", "required": False, "options": [
        {"value": "1", "label": "Male"},
        {"value": "2", "label": "Female"},
        {"value": "3", "label": "Indeterminate/intersex/unspecified"}
    ]},
    {"name": "phone", "type": "tel", "required": True},
    {"name": "otherphone", "type": "tel", "required": False},
    {"name": "student_email", "type": "email", "required": True},
    {"name": "address_1", "type": "text", "required": True},
    {"name": "address_2", "type": "text", "required": True},
    {"name": "city", "type": "text", "required": True},
    {"name": "state", "type": "text", "required": True},
    {"name": "country", "type": "select-one", "required": True, "options": "COUNTRY_MAP"},
    {"name": "postcode", "type": "number", "required": True},
    {"name": "campus_type", "type": "select-one", "required": False, "options": []},
    {"name": "mode_of_delivery", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "Face-to-Face"},
        {"value": "3", "label": "Blended"}
    ]},
    {"name": "ihm_fee_help", "type": "select-one", "required": False, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ]},

    {"name": "next_of_kin_name", "type": "text", "required": True},
    {"name": "next_of_kin_relationship", "type": "text", "required": False},
    {"name": "next_of_kin_phone", "type": "tel", "required": True},
    {"name": "next_of_kin_email", "type": "email", "required": False},

    {"name": "country_of_birth", "type": "text", "required": True},
    {"name": "passport_number", "type": "text", "required": True},
    {"name": "nationality", "type": "text", "required": True},
    {"name": "aborginal", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "No"},
        {"value": "2", "label": "Aboriginal"},
        {"value": "3", "label": "Torres Strait Islander"}
    ]},
    {"name": "rpl", "type": "select-one", "required": True, "options": [
        {"value": "False", "label": "No"},
        {"value": "True", "label": "Yes"}
    ]},
    {"name": "usi_status", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "Create your own USI"},
        {"value": "2", "label": "Hold Valid USI"}
    ]},
    {"name": "usi_number", "type": "text", "required": False},

    {"name": "address_proof", "type": "file", "required": True},
    {"name": "photoid_doc", "type": "file", "required": True},
    {"name": "medicare_doc", "type": "file", "required": True},
    {"name": "visa_doc", "type": "file", "required": False},
    {"name": "coe_doc", "type": "file", "required": False},

    {"name": "qualifications-0-qualification", "type": "select-one", "required": False, "options": [
        {"value": "1", "label": "Completion of Bachelor"},
        {"value": "2", "label": "Completed 3 years of Diploma after year 12"},
        {"value": "3", "label": "Other"}
    ]},
    {"name": "qualifications-0-other", "type": "text", "required": False},
    {"name": "qualifications-0-certificate_type", "type": "text", "required": False},
    {"name": "qualifications-0-start_date", "type": "date", "required": False},
    {"name": "qualifications-0-completion_date", "type": "date", "required": False},
    {"name": "qualifications-0-institution", "type": "text", "required": False},
    {"name": "qualifications-0-country", "type": "text", "required": False},
    {"name": "qualifications-0-language_of_instruction", "type": "text", "required": False},
    {"name": "qualifications-0-qualification_doc", "type": "file", "required": False},

    {"name": "experiences-0-company", "type": "text", "required": False},
    {"name": "experiences-0-position", "type": "text", "required": False},
    {"name": "experiences-0-start_date", "type": "date", "required": False},
    {"name": "experiences-0-completion_date", "type": "date", "required": False},
    {"name": "experiences-0-description", "type": "textarea", "required": False},
    {"name": "experiences-0-experience_doc", "type": "file", "required": False},

    {"name": "marketing_declaration", "type": "checkbox", "required": False},
    {"name": "student_bro_dec", "type": "checkbox", "required": True},
    {"name": "policy_dec", "type": "checkbox", "required": True},
    {"name": "usi_policy", "type": "checkbox", "required": True},
    {"name": "verify_policy", "type": "checkbox", "required": True}
]

GCAN_SCHEMA = [
   {"name": "student_first_name", "type": "text", "required": True},
    {"name": "student_middle_name", "type": "text", "required": False},
    {"name": "student_last_name", "type": "text", "required": True},
    {"name": "date_of_birth", "type": "date", "required": True},
    {"name": "gender", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "Male"},
        {"value": "2", "label": "Female"},
        {"value": "3", "label": "Indeterminate/intersex/unspecified"}
    ]},
    {"name": "phone", "type": "tel", "required": True},
    {"name": "otherphone", "type": "tel", "required": False},
    {"name": "student_email", "type": "email", "required": True},
    {"name": "address_1", "type": "text", "required": True},
    {"name": "address_2", "type": "text", "required": True},
    {"name": "city", "type": "text", "required": True},
    {"name": "state", "type": "text", "required": True},
    {"name": "country", "type": "select-one", "required": True, "options": "COUNTRY_MAP"},
    {"name": "postcode", "type": "number", "required": True},

    {"name": "specialisation", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "Australian Nursing Practice"},
        {"value": "2", "label": "Critical Care Nursing"},
        {"value": "3", "label": "Acute Care Nursing"},
        {"value": "4", "label": "Emergency Nursing"},
        {"value": "5", "label": "Neonatal Nursing"},
        {"value": "6", "label": "Paediatric Nursing"},
        {"value": "7", "label": "Mental Health Nursing"},
        {"value": "8", "label": "Gerontology Nursing"},
        {"value": "9", "label": "Orthopaedic Nursing"},
        {"value": "10", "label": "Diabetes Nursing"},
        {"value": "11", "label": "Palliative Care Nursing"},
        {"value": "12", "label": "Perioperative Nursing"},
        {"value": "13", "label": "Renal Nursing"},
        {"value": "14", "label": "No Specialisation"},
    ]},

    {"name": "student_type", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "International"},
        {"value": "2", "label": "Domestic"}
    ]},
    {"name": "student_sub_type", "type": "select-one", "required": True, "options": [
        {"value": "onshore", "label": "Onshore", "depends_on": {"student_type": "1"}},
        {"value": "offshore", "label": "Offshore", "depends_on": {"student_type": "1"}},
        {"value": "onshore", "label": "Onshore", "depends_on": {"student_type": "2"}}
     ]
    },

    {"name": "study_type", "type": "select-one", "required": True, "options": [
        {"value": "Full Time", "label": "Full Time"},
        {"value": "Part Time", "label": "Part Time"}
    ]},

    {"name": "campus_type", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "Melbourne (CBD)"},
        {"value": "2", "label": "Melbourne (North Melbourne)"},
        {"value": "3", "label": "Online"},
        {"value": "4", "label": "Perth(St.George Terrace)"},
        {"value": "5", "label": "Sydney(Wentworth St)"}
    ]},
    {"name": "mode_of_delivery", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "Face-to-Face"},
        {"value": "2", "label": "Hybrid"}
    ]},
    {"name": "ihm_fee_help", "type": "select-one", "required": False, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ]},

    {"name": "next_of_kin_name", "type": "text", "required": True},
    {"name": "next_of_kin_relationship", "type": "text", "required": True},
    {"name": "next_of_kin_phone", "type": "tel", "required": True},
    {"name": "next_of_kin_email", "type": "email", "required": False},

    {"name": "reg_nurse", "type": "select-one", "required": True, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ]},
    {"name": "reg_nurse_country", "type": "text", "required": False, "depends_on": {"reg_nurse": "True"}},
    {"name": "any_reg_authority", "type": "select-one", "required": True, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ]},
    {"name": "any_reg_authority_name", "type": "text", "required": False, "depends_on": {"any_reg_authority": "True"}},
    {"name": "employment_status", "type": "select-one", "required": True, "options": [
        {"value": "Salaried", "label": "Employed"},
        {"value": "Unemployed", "label": "Unemployed"},
        {"value": "Self-Employed", "label": "Self-Employed"},
        {"value": "Retired", "label": "Retired"},
        {"value": "Student", "label": "Student"}
    ]},
    {"name": "nursing_reg_doc", "type": "file", "required": False, "depends_on": {"reg_nurse": "True"}},
    {"name": "country_of_birth", "type": "text", "required": True},
    {"name": "passport_number", "type": "text", "required": True},
    {"name": "nationality", "type": "text", "required": True},
    {"name": "aborginal", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "No"},
        {"value": "2", "label": "Aboriginal"},
        {"value": "3", "label": "Torres Strait Islander"}
    ]},
    {"name": "rpl", "type": "select-one", "required": True, "options": [
        {"value": "False", "label": "No"},
        {"value": "True", "label": "Yes"}
    ]},
    {"name": "valid_visa", "type": "select-one", "required": True, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ], "depends_on": {"student_type": "1"}},
    {"name": "visa_type_subclass", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "Permanent Resident"},
        {"value": "2", "label": "Temporary Resident"},
        {"value": "3", "label": "Protection Visa"},
        {"value": "4", "label": "Humanitarian Visa"},
        {"value": "5", "label": "457 Visa"},
        {"value": "6", "label": "457 Dependant"},
        {"value": "7", "label": "Student Visa"},
        {"value": "9", "label": "Australian Citizen"},
        {"value": "10", "label": "New Zealand Citizen"},
        {"value": "11", "label": "Bridging visa"},
        {"value": "12", "label": "Permanent visa - Non-Humanitarian"},
        {"value": "13", "label": "Temporary visa - Partner (Provisional) visa - Subclass 309"},
        {"value": "14", "label": "Temporary visa - Special Category visa - Subclass 444"},
        {"value": "15", "label": "Temporary visa - Humanitarian Stay - Subclass 449"},
        {"value": "16", "label": "Temporary visa - Temporary Skill Shortage visa - Subclass 482 (secondary holder)"},
        {"value": "17", "label": "Temporary visa - Humanitarian Concern - Subclass 786"},
        {"value": "18", "label": "Temporary visa - Safe Haven Enterprise visa (SHEV) - Subclass 790"},
        {"value": "19", "label": "Temporary visa - Partner visa (Temporary) - Subclass 820 or 826"},
        {"value": "8", "label": "Other"}
    ], "depends_on": {"valid_visa": "True"}},
    {"name": "residential_status_other", "type": "text", "required": False, "depends_on": {"visa_type_subclass": "8"}},
    {"name": "valid_coe_code", "type": "select-one", "required": True, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ], "depends_on": {"student_type": "1"}},
    {"name": "coe_code", "type": "text", "required": False, "depends_on": {"valid_coe_code": "True"}},
    {"name": "visa_expiry_date", "type": "date", "required": False, "depends_on": {"valid_visa": "True"}},
    {"name": "usi_status", "type": "select-one", "required": True, "options": [
        {"value": "1", "label": "Create your own USI"},
        {"value": "2", "label": "Hold Valid USI"}
    ]},
    {"name": "usi_number", "type": "text", "required": True, "depends_on": {"usi_status": "2"}},
    {"name": "passport_doc", "type": "file", "required": True,"depends_on": {"student_type": "1"}},
    {"name": "address_proof","type": "file","required": True,"depends_on": {"student_type": "2"}},
    {"name": "photoid_doc","type": "file","required": True,"depends_on": {"student_type": "2"}},
    {"name": "medicare_doc","type": "file","required": True,"depends_on": {"student_type": "2"}},
    {"name": "visa_doc", "type": "file", "required": False},
    {"name": "coe_doc", "type": "file", "required": False},
    {"name": "english_first_language", "type": "select-one", "required": True, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ], "depends_on": {"student_type": "1"}},
    {"name": "education_comp_english", "type": "select-one", "required": False, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ], "depends_on": {"english_first_language": "True"}},
    {"name": "lang_if_not_english", "type": "text", "required": False, "depends_on": {"english_first_language": "False"}},
    {"name": "english_medium", "type": "select-one", "required": True, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ], "depends_on": {"english_first_language": "True"}},
    {"name": "valid_english_test", "type": "select-one", "required": True, "options": [
        {"value": "True", "label": "Yes"},
        {"value": "False", "label": "No"}
    ], "depends_on": {"student_type": "1"}},
    {"name": "english_test_expiry", "type": "date", "required": False, "depends_on": {"valid_english_test": "True"}},
    {"name": "test_name", "type": "text", "required": False, "depends_on": {"valid_english_test": "True"}},
    {"name": "overall_score", "type": "text", "required": False, "depends_on": {"valid_english_test": "True"}},
    {"name": "listening_score", "type": "text", "required": False, "depends_on": {"valid_english_test": "True"}},
    {"name": "reading_score", "type": "text", "required": False, "depends_on": {"valid_english_test": "True"}},
    {"name": "writing_score", "type": "text", "required": False, "depends_on": {"valid_english_test": "True"}},
    {"name": "speaking_score", "type": "text", "required": False, "depends_on": {"valid_english_test": "True"}},
    {"name": "eng_doc", "type": "file", "required": False, "depends_on": {"valid_english_test": "True"}},
    {"name": "qualifications-0-qualification", "type": "select-one", "required": False, "options": [
        {"value": "1", "label": "Completion of Bachelor"},
        {"value": "2", "label": "Completed 3 years of Diploma after year 12"},
        {"value": "3", "label": "Other"}
    ]},
    {"name": "qualifications-0-other", "type": "text", "required": False, "depends_on": {"qualifications-0-qualification": "3"}},
    {"name": "qualifications-0-certificate_type", "type": "text", "required": False},
    {"name": "qualifications-0-start_date", "type": "date", "required": False},
    {"name": "qualifications-0-completion_date", "type": "date", "required": False},
    {"name": "qualifications-0-institution", "type": "text", "required": False},
    {"name": "qualifications-0-country", "type": "text", "required": False},
    {"name": "qualifications-0-language_of_instruction", "type": "text", "required": False},
    {"name": "qualifications-0-qualification_doc", "type": "file", "required": False},
    {"name": "experiences-0-company", "type": "text", "required": False},
    {"name": "experiences-0-position", "type": "text", "required": False},
    {"name": "experiences-0-start_date", "type": "date", "required": False},
    {"name": "experiences-0-completion_date", "type": "date", "required": False},
    {"name": "experiences-0-description", "type": "textarea", "required": False},
    {"name": "experiences-0-experience_doc", "type": "file", "required": False},
    {"name": "marketing_declaration", "type": "checkbox", "required": False},
    {"name": "student_bro_dec", "type": "checkbox", "required": True},
    {"name": "policy_dec", "type": "checkbox", "required": True},
    {"name": "usi_policy", "type": "checkbox", "required": True},
    {"name": "verify_policy", "type": "checkbox", "required": True},
]
GENERIC_SCHEMA = [
  {
    "name": "student_first_name", "type": "text","required": True},
  {
    "name": "student_middle_name", "type": "text","required": False},
  {
    "name": "student_last_name","type": "text","required": True},
  {
    "name": "date_of_birth","type": "date","required": True},
  {
    "name": "gender",
    "type": "select-one",
    "required": True,
    "options": [
      {"value": "1","label": "Male"},
      {"value": "2","label": "Female"},
      {"value": "3","label": "Indeterminate/intersex/unspecified"}
    ]
  },
  {"name": "phone","type": "tel","required": True},
  {"name": "otherphone","type": "tel","required": False},
  {"name": "student_email","type": "email","required": True},
  {"name": "address_1","type": "text","required": True},
  {"name": "address_2","type": "text","required": True},
  {"name": "city","type": "text","required": True},
  {"name": "state","type": "text","required": True},
  {"name": "country","type": "select-one","required": True,"options": "COUNTRY_MAP"},
  {"name": "postcode","type": "number","required": True},
  {"name": "student_type","type": "select-one","required": True,
    "options": [
      {"value": "1","label": "International"},
      {"value": "2","label": "Domestic"}
    ]
  },
  {"name": "student_sub_type","type": "select-one","required": True,
    "options": [
      {"value": "onshore","label": "Onshore","depends_on": {"student_type": "1"}},
      {"value": "offshore","label": "Offshore","depends_on": {"student_type": "1"}},
      {"value": "onshore","label": "Onshore","depends_on": {"student_type": "2"}}
    ]
  },
  {"name": "study_type","type": "select-one","required": True,
    "options": [
      {"value": "Full Time","label": "Full Time"}
    ]
  },
  {"name": "campus_type","type": "select-one","required": True,
    "options": [
      {"value": "1","label": "Melbourne (CBD)"},
      {"value": "2","label": "Melbourne (North Melbourne)"},
      {"value": "3","label": "Online"},
      {"value": "4","label": "Perth(St.George Terrace)"},
      {"value": "5","label": "Sydney(Wentworth St)"}
    ]
  },
  {"name": "mode_of_delivery","type": "select-one","required": True,
    "options": [
      {"value": "1","label": "Face-to-Face"},
      {"value": "2","label": "Hybrid"}
    ]
  },
  {"name": "ihm_fee_help","type": "select-one","required": False,
    "options": [
      {"value": "True","label": "Yes"},
      {"value": "False","label": "No"}
    ]
  },
  {"name": "next_of_kin_name","type": "text","required": True},
  {"name": "next_of_kin_relationship","type": "text","required": True},
  {"name": "next_of_kin_phone","type": "tel","required": True},
  {"name": "next_of_kin_email","type": "email","required": False},
  {
    "name": "reg_nurse",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "True",
        "label": "Yes"
      },
      {
        "value": "False",
        "label": "No"
      }
    ]
  },
  {
    "name": "reg_nurse_country",
    "type": "text",
    "required": False,
    "depends_on": {
      "reg_nurse": "True"
    }
  },
  {
    "name": "any_reg_authority",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "True",
        "label": "Yes"
      },
      {
        "value": "False",
        "label": "No"
      }
    ]
  },
  {
    "name": "any_reg_authority_name",
    "type": "text",
    "required": False,
    "depends_on": {
      "any_reg_authority": "True"
    }
  },
  {
    "name": "employment_status",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "Salaried",
        "label": "Employed"
      },
      {
        "value": "Unemployed",
        "label": "Unemployed"
      },
      {
        "value": "Self-Employed",
        "label": "Self-Employed"
      },
      {
        "value": "Retired",
        "label": "Retired"
      },
      {
        "value": "Student",
        "label": "Student"
      }
    ]
  },
  {
    "name": "nursing_reg_doc",
    "type": "file",
    "required": False,
    "depends_on": {
      "reg_nurse": "True"
    }
  },
  {
    "name": "country_of_birth",
    "type": "text",
    "required": True
  },
  {
    "name": "passport_number",
    "type": "text",
    "required": True
  },
  {
    "name": "nationality",
    "type": "text",
    "required": True
  },
  {
    "name": "aborginal",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "1",
        "label": "No"
      },
      {
        "value": "2",
        "label": "Aboriginal"
      },
      {
        "value": "3",
        "label": "Torres Strait Islander"
      }
    ]
  },
  {
    "name": "rpl",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "False",
        "label": "No"
      },
      {
        "value": "True",
        "label": "Yes"
      }
    ]
  },
  {
    "name": "valid_visa",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "True",
        "label": "Yes"
      },
      {
        "value": "False",
        "label": "No"
      }
    ],
    "depends_on": {
      "student_type": "1"
    }
  },
  {
    "name": "visa_type_subclass",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "1",
        "label": "Permanent Resident"
      },
      {
        "value": "2",
        "label": "Temporary Resident"
      },
      {
        "value": "3",
        "label": "Protection Visa"
      },
      {
        "value": "4",
        "label": "Humanitarian Visa"
      },
      {
        "value": "5",
        "label": "457 Visa"
      },
      {
        "value": "6",
        "label": "457 Dependant"
      },
      {
        "value": "7",
        "label": "Student Visa"
      },
      {
        "value": "9",
        "label": "Australian Citizen"
      },
      {
        "value": "10",
        "label": "New Zealand Citizen"
      },
      {
        "value": "11",
        "label": "Bridging visa"
      },
      {
        "value": "12",
        "label": "Permanent visa - Non-Humanitarian"
      },
      {
        "value": "13",
        "label": "Temporary visa - Partner (Provisional) visa - Subclass 309"
      },
      {
        "value": "14",
        "label": "Temporary visa - Special Category visa - Subclass 444"
      },
      {
        "value": "15",
        "label": "Temporary visa - Humanitarian Stay - Subclass 449"
      },
      {
        "value": "16",
        "label": "Temporary visa - Temporary Skill Shortage visa - Subclass 482 (secondary holder)"
      },
      {
        "value": "17",
        "label": "Temporary visa - Humanitarian Concern - Subclass 786"
      },
      {
        "value": "18",
        "label": "Temporary visa - Safe Haven Enterprise visa (SHEV) - Subclass 790"
      },
      {
        "value": "19",
        "label": "Temporary visa - Partner visa (Temporary) - Subclass 820 or 826"
      },
      {
        "value": "8",
        "label": "Other"
      }
    ],
    "depends_on": {
      "valid_visa": "True"
    }
  },
  {
    "name": "residential_status_other",
    "type": "text",
    "required": False,
    "depends_on": {
      "visa_type_subclass": "8"
    }
  },
  {
    "name": "valid_coe_code",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "True",
        "label": "Yes"
      },
      {
        "value": "False",
        "label": "No"
      }
    ],
    "depends_on": {
      "student_type": "1"
    }
  },
  {
    "name": "coe_code",
    "type": "text",
    "required": False,
    "depends_on": {
      "valid_coe_code": "True"
    }
  },
  {
    "name": "visa_expiry_date",
    "type": "date",
    "required": False,
    "depends_on": {
      "valid_visa": "True"
    }
  },
  {
    "name": "usi_status",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "1",
        "label": "Create your own USI"
      },
      {
        "value": "2",
        "label": "Hold Valid USI"
      }
    ]
  },
  {
    "name": "usi_number",
    "type": "text",
    "required": False,
    "depends_on": {
      "usi_status": "2"
    }
  },
  {"name": "passport_doc","type": "file","required": True, "depends_on": {"student_type": "1"}},
  {"name": "address_proof","type": "file","required": True,"depends_on": {"student_type": "2"}},
  {"name": "photoid_doc","type": "file","required": True,"depends_on": {"student_type": "2"}},
  {"name": "medicare_doc","type": "file","required": True,"depends_on": {"student_type": "2"}},
  {"name": "visa_doc","type": "file","required": False,"depends_on": {"valid_visa": "True"}},
  {"name": "coe_doc","type": "file","required": False,"depends_on": {"valid_coe_code": "True"}},
  {
    "name": "english_first_language",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "True",
        "label": "Yes"
      },
      {
        "value": "False",
        "label": "No"
      }
    ],
    "depends_on": {
      "student_type": "1"
    }
  },
  {
    "name": "education_comp_english",
    "type": "select-one",
    "required": False,
    "options": [
      {
        "value": "True",
        "label": "Yes"
      },
      {
        "value": "False",
        "label": "No"
      }
    ],
    "depends_on": {
      "english_first_language": "True"
    }
  },
  {
    "name": "lang_if_not_english",
    "type": "text",
    "required": False,
    "depends_on": {
      "english_first_language": "False"
    }
  },
  {
    "name": "english_medium",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "True",
        "label": "Yes"
      },
      {
        "value": "False",
        "label": "No"
      }
    ],
    "depends_on": {
      "english_first_language": "True"
    }
  },
  {
    "name": "valid_english_test",
    "type": "select-one",
    "required": True,
    "options": [
      {
        "value": "True",
        "label": "Yes"
      },
      {
        "value": "False",
        "label": "No"
      }
    ],
    "depends_on": {
      "student_type": "1"
    }
  },
  {
    "name": "english_test_expiry",
    "type": "date",
    "required": False,
    "depends_on": {
      "valid_english_test": "True"
    }
  },
  {
    "name": "test_name",
    "type": "text",
    "required": False,
    "depends_on": {
      "valid_english_test": "True"
    }
  },
  {
    "name": "overall_score",
    "type": "text",
    "required": False,
    "depends_on": {
      "valid_english_test": "True"
    }
  },
  {
    "name": "listening_score",
    "type": "text",
    "required": False,
    "depends_on": {
      "valid_english_test": "True"
    }
  },
  {
    "name": "reading_score",
    "type": "text",
    "required": False,
    "depends_on": {
      "valid_english_test": "True"
    }
  },
  {
    "name": "writing_score",
    "type": "text",
    "required": False,
    "depends_on": {
      "valid_english_test": "True"
    }
  },
  {
    "name": "speaking_score",
    "type": "text",
    "required": False,
    "depends_on": {
      "valid_english_test": "True"
    }
  },
  {
    "name": "eng_doc",
    "type": "file",
    "required": False,
    "depends_on": {
      "valid_english_test": "True"
    }
  },
  {
    "name": "qualifications-0-qualification",
    "type": "select-one",
    "required": False,
    "options": [
      {
        "value": "1",
        "label": "Completion of Bachelor"
      },
      {
        "value": "2",
        "label": "Completed 3 years of Diploma after year 12"
      },
      {
        "value": "3",
        "label": "Other"
      }
    ]
  },
  {
    "name": "qualifications-0-other",
    "type": "text",
    "required": False,
    "depends_on": {
      "qualifications-0-qualification": "3"
    }
  },
  {
    "name": "qualifications-0-certificate_type",
    "type": "text",
    "required": False
  },
  {
    "name": "qualifications-0-start_date",
    "type": "date",
    "required": False
  },
  {
    "name": "qualifications-0-completion_date",
    "type": "date",
    "required": False
  },
  {
    "name": "qualifications-0-institution",
    "type": "text",
    "required": False
  },
  {
    "name": "qualifications-0-country",
    "type": "text",
    "required": False
  },
  {
    "name": "qualifications-0-language_of_instruction",
    "type": "text",
    "required": False
  },
  {
    "name": "qualifications-0-qualification_doc",
    "type": "file",
    "required": False
  },
  {
    "name": "experiences-0-company",
    "type": "text",
    "required": False
  },
  {
    "name": "experiences-0-position",
    "type": "text",
    "required": False
  },
  {
    "name": "experiences-0-start_date",
    "type": "date",
    "required": False
  },
  {
    "name": "experiences-0-completion_date",
    "type": "date",
    "required": False
  },
  {
    "name": "experiences-0-description",
    "type": "textarea",
    "required": False
  },
  {
    "name": "experiences-0-experience_doc",
    "type": "file",
    "required": False
  },
  {
    "name": "marketing_declaration",
    "type": "checkbox",
    "required": False
  },
  {
    "name": "student_bro_dec",
    "type": "checkbox",
    "required": True
  },
  {
    "name": "policy_dec",
    "type": "checkbox",
    "required": True
  },
  {
    "name": "usi_policy",
    "type": "checkbox",
    "required": True
  },
  {
    "name": "verify_policy",
    "type": "checkbox",
    "required": True
  }
]



COURSE_SCHEMA_MAP = {
    "Bachelor of Nursing": NURSING_SCHEMA,
    "Masters of Nursing": NURSING_SCHEMA,
    "Bachelor of Social Work": SOCIAL_WORK_SCHEMA,
    "GCAN - Graduate Certificate in Advanced Nursing (Specialisation)": GCAN_SCHEMA,
    "EAP - English for Academic Purposes": GENERIC_SCHEMA,
    "General English": GENERIC_SCHEMA,
    "Master of Nursing (Online)": GENERIC_SCHEMA,
    "Bridge to RN Program": GENERIC_SCHEMA,
    
}



NURSING_STEP_FIELDS = [
    # Step 1: Personal details + next of kin (up to next_of_kin_email)
    [
        "student_first_name", "student_middle_name", "student_last_name",
        "date_of_birth", "gender", "phone", "otherphone", "student_email",
        "address_1", "address_2", "city", "state", "country", "postcode",
        "campus_type", "mode_of_delivery", "ihm_fee_help",
        "next_of_kin_name", "next_of_kin_relationship", "next_of_kin_phone", "next_of_kin_email"
    ],
    # Step 2: Nurse registration, registration authority, employment, residency, documents, etc. (reg_nurse to coe_doc)
    [
        "reg_nurse", "reg_nurse_country", "nursing_reg_doc",
        "any_reg_authority", "any_reg_authority_name",
        "employment_status", "country_of_birth", "passport_number", "nationality",
        "aborginal", "rpl", "usi_status", "usi_number",
        "address_proof", "photoid_doc", "medicare_doc", "visa_doc", "coe_doc"
    ],
    # Step 3: Qualifications, experience, declarations (qualifications-0-qualification to verify_policy)
    [
        "qualifications-0-qualification", "qualifications-0-other", "qualifications-0-certificate_type",
        "qualifications-0-start_date", "qualifications-0-completion_date", "qualifications-0-institution",
        "qualifications-0-country", "qualifications-0-language_of_instruction", "qualifications-0-qualification_doc",
        "experiences-0-company", "experiences-0-position", "experiences-0-start_date",
        "experiences-0-completion_date", "experiences-0-description", "experiences-0-experience_doc",
        "marketing_declaration", "student_bro_dec", "policy_dec", "usi_policy", "verify_policy"
    ],
]

SOCIAL_WORK_STEP_FIELDS = [
    # Step 1: Personal details + next of kin (up to next_of_kin_email)
    [
        "student_first_name", "student_middle_name", "student_last_name",
        "date_of_birth", "gender", "phone", "otherphone", "student_email",
        "address_1", "address_2", "city", "state", "country", "postcode",
        "campus_type", "mode_of_delivery", "ihm_fee_help",
        "next_of_kin_name", "next_of_kin_relationship", "next_of_kin_phone", "next_of_kin_email"
    ],
    # Step 2: Nurse registration, registration authority, employment, residency, documents, etc. (reg_nurse to coe_doc)
    [
        "country_of_birth", "passport_number", "nationality",
        "aborginal", "rpl", "usi_status", "usi_number",
        "address_proof", "photoid_doc", "medicare_doc", "visa_doc", "coe_doc"
    ],
    # Step 3: Qualifications, experience, declarations (qualifications-0-qualification to verify_policy)
    [
        "qualifications-0-qualification", "qualifications-0-other", "qualifications-0-certificate_type",
        "qualifications-0-start_date", "qualifications-0-completion_date", "qualifications-0-institution",
        "qualifications-0-country", "qualifications-0-language_of_instruction", "qualifications-0-qualification_doc",
        "experiences-0-company", "experiences-0-position", "experiences-0-start_date",
        "experiences-0-completion_date", "experiences-0-description", "experiences-0-experience_doc",
        "marketing_declaration", "student_bro_dec", "policy_dec", "usi_policy", "verify_policy"
    ],
]

GCAN_STEP_FIELDS = [
    # Step 1: Personal & Contact Details, Student Type, Kin, Employment
    [
  "student_first_name",
  "student_middle_name",
  "student_last_name",
  "date_of_birth",
  "gender",
  "phone",
  "otherphone",
  "student_email",
  "address_1",
  "address_2",
  "city",
  "state",
  "country",
  "postcode",
  "specialisation",
  "student_type",
  "student_sub_type",
  "study_type",
  "campus_type",
  "mode_of_delivery",
  "ihm_fee_help",
  "next_of_kin_name",
  "next_of_kin_relationship",
  "next_of_kin_phone",
  "next_of_kin_email"
],

    # Step 2: All Registration, Residency, and Visa-related fields
    [
  "reg_nurse",
  "reg_nurse_country",
  "any_reg_authority",
  "any_reg_authority_name",
  "employment_status",
  "nursing_reg_doc",
  "country_of_birth",
  "passport_number",
  "nationality",
  "aborginal",
  "rpl",
  "valid_visa",
  "visa_type_subclass",
  "residential_status_other",
  "valid_coe_code",
  "coe_code",
  "visa_expiry_date",
  "usi_status",
  "usi_number",
  "passport_doc",
  "address_proof",
  "photoid_doc",
  "medicare_doc",
  "visa_doc",
  "coe_doc"
],

    # Step 3: English proficiency, qualifications, experience, and declarations
    [
  "english_first_language",
  "education_comp_english",
  "lang_if_not_english",
  "english_medium",
  "valid_english_test",
  "english_test_expiry",
  "test_name",
  "overall_score",
  "listening_score",
  "reading_score",
  "writing_score",
  "speaking_score",
  "eng_doc",
  "qualifications-0-qualification",
  "qualifications-0-other",
  "qualifications-0-certificate_type",
  "qualifications-0-start_date",
  "qualifications-0-completion_date",
  "qualifications-0-institution",
  "qualifications-0-country",
  "qualifications-0-language_of_instruction",
  "qualifications-0-qualification_doc",
  "experiences-0-company",
  "experiences-0-position",
  "experiences-0-start_date",
  "experiences-0-completion_date",
  "experiences-0-description",
  "experiences-0-experience_doc",
  "marketing_declaration",
  "student_bro_dec",
  "policy_dec",
  "usi_policy",
  "verify_policy"
]
]
GENERIC_STEP_FIELDS = [
    # Step 1: Personal & Contact Details, Student Type, Kin, Employment
    [
  "student_first_name",
  "student_middle_name",
  "student_last_name",
  "date_of_birth",
  "gender",
  "phone",
  "otherphone",
  "student_email",
  "address_1",
  "address_2",
  "city",
  "state",
  "country",
  "postcode",
  "student_type",
  "student_sub_type",
  "campus_type",
  "mode_of_delivery",
  "ihm_fee_help",
  "next_of_kin_name",
  "next_of_kin_relationship",
  "next_of_kin_phone",
  "next_of_kin_email"
],

    # Step 2: All Registration, Residency, and Visa-related fields
    [
  "reg_nurse",
  "reg_nurse_country",
  "any_reg_authority",
  "any_reg_authority_name",
  "employment_status",
  "nursing_reg_doc",
  "country_of_birth",
  "passport_number",
  "nationality",
  "aborginal",
  "rpl",
  "valid_visa",
  "visa_type_subclass",
  "residential_status_other",
  "valid_coe_code",
  "coe_code",
  "visa_expiry_date",
  "usi_status",
  "usi_number",
  "passport_doc",
  "address_proof",
  "photoid_doc",
  "medicare_doc",
  "visa_doc",
  "coe_doc"
],

    # Step 3: English proficiency, qualifications, experience, and declarations
    [
  "english_first_language",
  "education_comp_english",
  "lang_if_not_english",
  "english_medium",
  "valid_english_test",
  "english_test_expiry",
  "test_name",
  "overall_score",
  "listening_score",
  "reading_score",
  "writing_score",
  "speaking_score",
  "eng_doc",
  "qualifications-0-qualification",
  "qualifications-0-other",
  "qualifications-0-certificate_type",
  "qualifications-0-start_date",
  "qualifications-0-completion_date",
  "qualifications-0-institution",
  "qualifications-0-country",
  "qualifications-0-language_of_instruction",
  "qualifications-0-qualification_doc",
  "experiences-0-company",
  "experiences-0-position",
  "experiences-0-start_date",
  "experiences-0-completion_date",
  "experiences-0-description",
  "experiences-0-experience_doc",
  "marketing_declaration",
  "student_bro_dec",
  "policy_dec",
  "usi_policy",
  "verify_policy"
]
]


STEP_FIELD_MAPPINGS = {
    "Bachelor of Nursing": NURSING_STEP_FIELDS,
    "Masters of Nursing": NURSING_STEP_FIELDS,
    "Bachelor of Social Work": SOCIAL_WORK_STEP_FIELDS,
    "GCAN - Graduate Certificate in Advanced Nursing (Specialisation)": GCAN_STEP_FIELDS,
    "EAP - English for Academic Purposes": GENERIC_STEP_FIELDS,
    "General English": GENERIC_STEP_FIELDS,
    "Master of Nursing (Online)": GENERIC_STEP_FIELDS,
    "Bridge to RN Program": GENERIC_STEP_FIELDS,
    
}