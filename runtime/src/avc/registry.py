from copy import deepcopy

PROJECTS = {
    "BIBLR": {
        "project_id": "BIBLR",
        "name": "Biblr",
        "repository": "Mayerikson/Biblr",
        "supervisor": "BIBLR-SUPERVISOR",
        "connection_status": "NOT_CONNECTED",
    },
    "PIA": {
        "project_id": "PIA",
        "name": "Portfolio Intelligence Agent",
        "repository": "Mayerikson/Portfolio-Intelligence-Agent",
        "supervisor": "PIA-SUPERVISOR",
        "connection_status": "NOT_CONNECTED",
    },
    "ICS": {
        "project_id": "ICS",
        "name": "Intelligence Commerce Studio",
        "repository": "Mayerikson/intelligence-commerce-studio",
        "supervisor": "ICS-SUPERVISOR",
        "connection_status": "NOT_CONNECTED",
    },
}

def list_projects():
    return [deepcopy(PROJECTS[key]) for key in sorted(PROJECTS)]

def get_project(project_id):
    item = PROJECTS.get(project_id.upper())
    return deepcopy(item) if item else None
