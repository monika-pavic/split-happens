# Reflection

## What We Learned
- Designing a layered architecture
- Working with FastAPI and SQLAlchemy
- Implementing balance and settlement algorithms
- Structuring services and database operations
- Using Git for collaborative development
- Building a desktop UI using the Flet framework
- Integrating a Python-based frontend with a REST API backend

---

## Challenges
- Designing the correct balance model
- Handling settlements between multiple users
- Synchronizing frontend and backend
- Managing project scope and time constraints
- Working with **Flet**, which is still in a pre-release stage

Because Flet is not yet a fully stable and mature framework, we experienced:

- Limited documentation for advanced features
- Inconsistent behavior between UI components
- Lack of examples for more complex UI patterns
- Difficulty debugging UI-related issues

This required additional experimentation and manual testing to achieve the desired results.

---

## What We Would Do Differently
- Start with automated tests earlier
- Set up CI/CD from the beginning
- Define clearer milestones earlier
- Improve UI flows and error handling
- Evaluate the stability of UI frameworks more carefully before choosing them

In a production scenario, we would likely:

- Choose a more mature frontend framework, or
- Use a web-based frontend (e.g. React or Vue) for better long-term maintainability