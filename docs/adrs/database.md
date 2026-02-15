# Architecture Decision Record: Use of SQLite as Database

**Title:** Use of SQLite as Database

## Context

Our development team is currently defining the data storage solution for the application.  
We evaluated different database systems to determine which option would best fit the requirements, deployment model, and complexity of our project.

The options considered included:

- SQLite
- PostgreSQL
- MySQL

The application is designed as a lightweight group expense management system with a Python backend and a local or small-scale deployment environment.

## Decision

We have decided to use **SQLite** as the primary database for this project.

## Justification

The decision to use SQLite was based on the following reasons:

1. **Simplicity of setup:** SQLite does not require a separate database server, making it easy to install, configure, and run.
2. **Lightweight and efficient:** For the size and expected usage of our application, SQLite provides sufficient performance without unnecessary overhead.
3. **Local development friendliness:** SQLite stores data in a single file, which simplifies development, testing, and version control.
4. **Reduced operational complexity:** Since there is no database server to maintain, deployment and configuration are significantly simpler.
5. **Sufficient for project scope:** The expected number of users and transactions is small enough that a full-scale database server is not required.

## Alternatives

The other database options considered were:

- **PostgreSQL:** A powerful and scalable relational database system. However, it requires a separate server setup and maintenance, which is unnecessary for the current project scope.
- **MySQL:** A widely used relational database system. Similar to PostgreSQL, it introduces additional configuration and operational overhead that is not needed for this application.

## Consequences

### Positive

- Easy setup and deployment
- Minimal configuration required
- Lightweight and fast for small to medium workloads
- Suitable for local and single-instance applications

### Negative

- Limited scalability compared to server-based databases
- Not ideal for high-concurrency or distributed environments
- Migration to another database may be required for large-scale production use

## Conclusion

Based on the project requirements, expected usage, and simplicity goals, SQLite is the most appropriate database choice. It provides a lightweight, easy-to-manage solution that fits well with the architecture and scope of the application.
