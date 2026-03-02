from statistics import mean

CLUSTERS = {
    "Data Analyst": {
        "skills": {
            "python",
            "sql",
            "excel",
            "statistics",
            "tableau",
            "power bi",
            "data visualization",
            "machine learning",
        },
        "internships": [
            "Business Intelligence",
            "Market Research Analytics",
            "Data Operations",
            "Product Analytics",
        ],
        "recommendations": [
            "Build an end-to-end dashboard from raw CSV data.",
            "Contribute to an open data analysis project on GitHub.",
            "Practice KPI storytelling with weekly business case studies.",
        ],
    },
    "Software Developer": {
        "skills": {
            "python",
            "java",
            "c++",
            "javascript",
            "flask",
            "django",
            "react",
            "git",
            "apis",
            "data structures",
        },
        "internships": [
            "Backend Engineering",
            "Full Stack Development",
            "Quality Engineering",
            "Platform Engineering",
        ],
        "recommendations": [
            "Develop and deploy a full-stack CRUD platform.",
            "Solve algorithmic challenges three times weekly.",
            "Write technical documentation and API specs for every project.",
        ],
    },
    "UI/UX Designer": {
        "skills": {
            "figma",
            "adobe xd",
            "wireframing",
            "prototyping",
            "user research",
            "design systems",
            "visual design",
            "interaction design",
        },
        "internships": [
            "Product Design",
            "UX Research",
            "Interaction Design",
            "Design Ops",
        ],
        "recommendations": [
            "Create a portfolio with at least 3 real problem redesigns.",
            "Conduct usability testing and document findings.",
            "Master a reusable component-based design system workflow.",
        ],
    },
}

BASELINE_SKILLS = {
    "communication",
    "problem solving",
    "teamwork",
    "time management",
}


def normalize_skills(raw_skills):
    return {skill.strip().lower() for skill in raw_skills if skill.strip()}


def infer_cluster(student_skills):
    scores = {}
    for cluster, data in CLUSTERS.items():
        overlap = len(student_skills & data["skills"])
        denominator = max(1, len(data["skills"]))
        scores[cluster] = round((overlap / denominator) * 100, 2)
    top_cluster = max(scores, key=scores.get)
    return top_cluster, scores


def compute_alignment_score(skills, cluster_scores, cgpa):
    skill_score = max(cluster_scores.values())
    baseline_score = round((len(skills & BASELINE_SKILLS) / len(BASELINE_SKILLS)) * 100, 2)
    cgpa_score = min(100, max(0, (float(cgpa) / 10) * 100))
    final_score = round(mean([skill_score, baseline_score, cgpa_score]), 2)
    return final_score


def detect_skill_gaps(cluster_name, student_skills):
    required = CLUSTERS[cluster_name]["skills"]
    missing = sorted(required - student_skills)
    return missing[:6]


def build_roadmap(cluster_name, skill_gaps):
    stage_one = [
        f"Complete fundamentals of {cluster_name} and strengthen core concepts.",
        "Set up a weekly learning sprint (5-7 hours) with measurable goals.",
    ]
    stage_two = [
        f"Focus on closing top skill gaps: {', '.join(skill_gaps[:3]) or 'domain practice'}.",
        "Build 1 guided project and publish it with documentation.",
    ]
    stage_three = [
        "Create interview-oriented portfolio assets and mock presentations.",
        "Apply to targeted internships and iterate based on recruiter feedback.",
    ]

    return {
        "0-30 Days": stage_one,
        "31-60 Days": stage_two,
        "61-90 Days": stage_three,
    }


def generate_recommendations(cluster_name, skill_gaps, project_interest):
    cluster_recs = CLUSTERS[cluster_name]["recommendations"]
    adaptive = []
    if skill_gaps:
        adaptive.append(f"Prioritize learning: {', '.join(skill_gaps[:4])}.")
    if project_interest:
        adaptive.append(
            f"Design a capstone around '{project_interest}' aligned to {cluster_name} expectations."
        )
    return cluster_recs + adaptive


def map_internship_domains(cluster_name):
    return CLUSTERS[cluster_name]["internships"]


def evaluate_student(payload):
    normalized_skills = normalize_skills(payload["skills"])
    cluster_name, cluster_scores = infer_cluster(normalized_skills)
    alignment_score = compute_alignment_score(normalized_skills, cluster_scores, payload["cgpa"])
    skill_gaps = detect_skill_gaps(cluster_name, normalized_skills)
    recommendations = generate_recommendations(
        cluster_name, skill_gaps, payload.get("project_interest", "")
    )
    roadmap = build_roadmap(cluster_name, skill_gaps)
    internship_domains = map_internship_domains(cluster_name)

    return {
        "cluster_name": cluster_name,
        "cluster_scores": cluster_scores,
        "alignment_score": alignment_score,
        "skill_gaps": skill_gaps,
        "recommendations": recommendations,
        "roadmap": roadmap,
        "internship_domains": internship_domains,
    }
