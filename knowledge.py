
facts = [
    ("is_a", "Main Gate", "EntryPoint"),
    ("is_a", "Administration Block", "OfficeSpace"),
    ("is_a", "Library", "AcademicSpace"),
    ("is_a", "Science Lab", "AcademicSpace"),
    ("is_a", "Student Affairs", "OfficeSpace"),
    ("is_a", "Cafeteria", "SocialSpace"),

    ("offers", "Main Gate", "SecurityCheck"),
    ("offers", "Administration Block", "Registration"),
    ("offers", "Library", "Study"),
    ("offers", "Science Lab", "Experiments"),
    ("offers", "Student Affairs", "Counselling"),
    ("offers", "Cafeteria", "Meals"),

    ("requires", "Main Gate", "StudentID"),
    ("requires", "Library", "LibraryCard"),
    ("requires", "Science Lab", "LabCoat"),

    ("staffed_by", "Main Gate", "SecurityGuard"),
    ("staffed_by", "Library", "Librarian"),
    ("staffed_by", "Science Lab", "LabTechnician"),

    ("has_rule", "Library", "Silence"),
    ("has_rule", "Science Lab", "SafetyGear"),

    ("one_km_to", "Administration Block", "Library"),
    ("one_km_to", "Library", "Cafeteria"),
    ("one_km_to", "Student Affairs", "Administration Block"),
    ("one_km_to", "Main Gate", "Science Lab"),
    ("two_km_to", "Main Gate", "Science Lab"),
    ("two_km_to", "Main Gate", "Cafeteria"),
    ("two_km_to", "Administration Block", "Science Lab"),
    ("two_km_to", "Student Affairs", "Science Lab"),
    ("two_km_to", "Science Lab", "Cafeteria"),
    ("three_km_to", "Library", "Science Lab"),
    ("three_km_to", "Student Affairs", "Main Gate"),
]
