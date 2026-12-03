def health_check():
    return {
        "status": "healthy",
        "application": "devops-git-lab"
    }

print(health_check())
