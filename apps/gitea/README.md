# Gitea

Keep your code with its whole history, work on it with others and follow what still has to be done. It looks and works
much like GitHub, but it is yours. Choose it for a team project or for all your school work together.

## Right after it is online

Open the address, sign in and make a repository. Gitea then shows the commands to put your code in it, such as:

```text
git remote add origin http://ADDRESS/owner/project.git
git push -u origin main
```

## Good to know

- Git asks for your user name and password over `http`. An SSH key does not work here.
- Give the others of your team an account and add them to a repository, or make an organization together.
- It cannot send email by itself, so nobody gets a message when something changes.
- Everybody who works with Git has a whole copy of the code, but not of issues. There is no automatic copy of its folder.
- As long as the address starts with `http://`, others on the same network can read along. Do not use a password you
  use anywhere else.

## More

- [Documentation of Gitea](https://docs.gitea.com/)
