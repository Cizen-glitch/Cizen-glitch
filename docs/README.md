# CIZEN portfolio website

This dependency-free HTML/CSS/JS portfolio is prepared for **GitHub Pages**. It runs without npm, paid APIs, backend services, cookies, or tracking.

## Publishing on a free plan

1. Open repository **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select **main** and **/docs**, then Save.
4. After GitHub completes deployment, the public URL should be: https://cizen-glitch.github.io/Cizen-glitch/

The GitHub connector cannot perform the necessary Pages administration operation, so **deploying the site requires the repository owner to enable Pages manually**. The repository README intentionally does not claim the site is live yet.

## Local preview

From the root: run \`python3 -m http.server 8000 --directory docs\`, then open http://localhost:8000.

## Safety

- No third-party JavaScript or tracking.
- GitHub links open separately with \`rel="noopener noreferrer"\`.
- Terminal commands are preset client-side responses, **not an AI model or shell**.
- Do not put client secrets or private code in this public directory.
