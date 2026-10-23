def create_email(username, domain="example.com"):
    return f"{username}@{domain}"


print(create_email("john_doe"))                  
print(create_email("alice", domain="company.org")) 