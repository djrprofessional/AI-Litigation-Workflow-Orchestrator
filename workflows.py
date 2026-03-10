def route_document(doc_type: str) -> str:
    routes = {"email": "privilege_review", "presentation": "fact_summary", "contract": "issue_extraction"}
    return routes.get(doc_type, "general_review")
