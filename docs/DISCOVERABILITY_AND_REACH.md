# Discoverability, search intent, and project reach

**Purpose:** make Pleccative findable by the people who would genuinely care about it, and make the project understandable to people and automated search systems once they arrive.

**Important limit:** the keyword phrases below are research hypotheses based on mathematical vocabulary and query intent. They are not reported search-volume measurements. No paid keyword database or verified site-analytics property has been used for this document.

## 1. Position the project accurately

The memorable project name is **Pleccative**. The clearest descriptor is:

> An explicit three-sign algebra with commutative non-associative addition and distributive commutative multiplication.

Use “Pleccative Number Theory” as the existing project name if desired, but do not rely on “number theory” as the sole category description. Most readers interpret number theory as the study of integers, primes, congruences, Diophantine equations, and related topics. The mathematical object presented here is more directly an **algebraic structure**.

Use established classification language as well as the name. See [Related work and mathematical positioning](RELATED_WORK.md): the construction satisfies the displayed conditions of the additively non-associative semiring (`+-NA semiring`) definition in Dawood and Megahed (2023), and it is also a distributive magma in the broad sense discussed by López-Permouth and Rowen (2018).

## 2. Search phrases to target

Treat these as clusters. Use the phrases naturally in the title, opening description, section headings, link labels, and dedicated explanations. Do not repeat every variant on every page.

### Cluster A — mathematical classification

Primary, highest relevance:

- additively non-associative semiring
- +-NA semiring
- non-associative semiring
- distributive magma
- non-associative algebraic structure
- commutative non-associative addition
- commutative distributive algebra

Suggested page: the mathematical positioning / related-work page and the main README.

### Cluster B — the exact mathematical question

- when is a three-term sum associative
- associativity criterion for non-associative addition
- examples of commutative non-associative operations
- can multiplication distribute over non-associative addition
- algebra with distributive multiplication but non-associative addition
- dominant-magnitude cancellation operation

Suggested page: the associativity theorem. Lead with the actual iff criterion rather than a long introduction.

### Cluster C — how the construction works

- cyclic group of order three algebra
- algebra based on three cyclic signs
- signed magnitude algebra
- multiplication of cyclic signs
- algebraic operations on sign-magnitude pairs
- non-associative arithmetic example

Suggested page: the v1.0 specification and interactive explorer.

### Cluster D — computation and formal reasoning

- Python implementation of algebraic structures
- exhaustive testing of algebraic laws
- finite model checking for algebra
- Lean 4 non-associative algebra formalization
- formal proof of distributivity

Suggested page: computational evidence now; a Lean 4 page only after a real formalization exists.

### What not to target

Avoid broad, weakly related phrases such as “number theory,” “math solver,” “AI mathematics,” “algebra calculator,” or “abstract algebra course” as primary targets. They imply a different product or a much broader teaching resource. The page can use them in context only when it truly provides that material.

## 3. What each visitor needs immediately

Different visitors arrive with different questions.

| Visitor | First question | Evidence to show |
|---|---|---|
| Algebra researcher | What precise class and laws? | Definitions, known terminology, proofs, related work |
| Student | What is unusual about the operations? | Worked example and plain-language rule |
| Programmer | Can I run it? | Python command, dependency statement, test output |
| Proof assistant contributor | What is proved and what remains? | Formalization roadmap and clean theorem statements |
| Search / answer engine | What is the central result? | Short definition, theorem, assumptions, stable links |

The first screen should answer: what the model is, what makes it different, and where the complete proof lives.

## 4. The content architecture worth building

A single landing page is a useful front door, not the entire research site. A focused static site can give each search intent a permanent destination.

| Page | Main job |
|---|---|
| Home | One-paragraph definition, central theorem, interactive entry point |
| Model / specification | Carrier, signs, addition, multiplication, conventions |
| Associativity theorem | Full iff result, proof, equality boundary, exact counts |
| Worked examples | Three or four fully evaluated expressions with parentheses |
| Computational evidence | Python reference, test commands, bounds, reproducible outputs |
| Related work | Established classes, cited literature, careful comparison |
| Formalization | Lean/Rocq status, files, build command, theorem coverage |
| FAQ | Direct answers to the recurring conceptual questions |

Do not manufacture dozens of thin pages for keyword variants. Each page should answer a distinct real question and add information that is not duplicated elsewhere.

## 5. FAQ questions worth answering in visible page text

Use concise, direct answers. These are plausible user-intent phrases, not measured top queries.

1. **What is Pleccative Number Theory?**  
   An explicitly defined algebraic model pairing one of three cyclic sign labels with a positive integer magnitude, plus a distinguished zero.

2. **Is Pleccative a semiring?**  
   Not a classical semiring, because its addition is not associative. Its operations do satisfy the displayed axioms of the additively non-associative semiring class (`+-NA semiring`) defined by Dawood and Megahed (2023).

3. **Can multiplication distribute over non-associative addition?**  
   Yes. In Pleccative, multiplying by a fixed nonzero element permutes the signs and scales magnitudes in a way that preserves every branch of the addition rule.

4. **When do the two three-term bracketings agree?**  
   For three distinct signs in a fixed order, exactly when the middle magnitude is at least the sum of the outer two: `b ≥ a + c`.

5. **Why are the signs +, −, and | not ordinary integer signs?**  
   They label the three elements of a cyclic group of order three. Their product follows the cycle rather than ordinary signed multiplication.

6. **Can I run or verify the model?**  
   Yes. The Python reference implementation and standard-library regression tests are in the public repository.

7. **Has the construction been proved new?**  
   No. The repository is an explicit model with a growing proof record; originality requires a systematic literature comparison.

## 6. Keyword data: what exists and what it can tell us

There is no single public database that exposes every search made by “millions of people.” Useful tools expose different partial views:

- **Google Trends** shows sampled, aggregated and anonymized query interest, related queries and rising terms. It is a relative trend tool, not a complete count of searches. Google says very low-volume terms can appear as zero, so a zero beside “+-NA semiring” does not prove nobody searches for it.
- **Google Keyword Planner** produces keyword ideas and advertising-oriented estimates. Google says very-low-volume terms may not be discoverable or forecastable. This makes it weak evidence for highly specialized mathematical phrases.
- **Google Search Console** is the most useful source after a website is deployed and its ownership is verified. Its Performance report shows real queries that generated impressions and clicks for the property, plus click-through rate and average position.
- **Bing Webmaster Tools** provides indexing and search-performance diagnostics for Bing. Bing also describes how crawlability, sitemaps, accurate content and external links support its search and Copilot grounding experiences.

Official documentation:
- [Google Trends: keyword research](https://developers.google.com/search/docs/monitor-debug/trends-start)
- [Google Trends: associated searches](https://support.google.com/trends/answer/4355000)
- [Google Trends: data limitations](https://support.google.com/trends/answer/4365533)
- [Google Keyword Planner](https://support.google.com/google-ads/answer/7337243)
- [Search Console performance reports](https://support.google.com/webmasters/answer/10268906)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)
- [Bing Webmaster Guidelines](https://www.bing.com/webmasters/help/bing-webmaster-guidelines-30fba23a)

### A practical no-budget research routine

1. Enter the Cluster A and B phrases into Google Trends. Try Worldwide and Nigeria separately, then compare related terms. Expect sparse terms to show zero or no useful trend.
2. Use ordinary Google search suggestions and the “related searches” section to collect alternative wording. Record exact phrases rather than guessing search volume.
3. After deployment, verify the site in Google Search Console and Bing Webmaster Tools. Revisit the actual query reports and promote phrases that earn relevant impressions.
4. Do not quote estimated monthly searches unless the tool, region, date range, and metric are recorded.

## 7. Technical discovery checklist

### Repository presentation

GitHub's own repository guidance supports adding relevant repository topics, a clear About description, a README, citation metadata, and a social preview image.

Suggested About description:

> An explicit three-sign algebra: commutative non-associative addition, distributive commutative multiplication, an exact associativity theorem, Python tests, and an interactive explorer.

Suggested GitHub topics (choose the closest existing topics; do not create a long list of near-duplicates):

- `abstract-algebra`
- `algebra`
- `non-associative-algebra`
- `semiring`
- `distributive-magma`
- `mathematics`
- `python`

Add `lean4` only after Lean source code actually exists.

GitHub recommends a social preview image of 1280 × 640 pixels for the best display. A custom preview should show the three-sign motif, the title “Pleccative,” and the line “Commutative addition. Distributive multiplication. A precise associativity boundary.” Keep the design high-contrast and avoid tiny mathematical text.

### Website presentation

- Use one descriptive page title and a human-readable meta description.
- Add a favicon and a social-sharing image.
- Use semantic HTML headings, visible text, meaningful alt text and crawlable links.
- Keep the central definitions and theorem in normal page text, not only inside JavaScript output, an image or a canvas.
- Add a sitemap once the final public site URL is known.
- Add a canonical URL only after the permanent public URL has been selected.
- Test the published site with Search Console URL Inspection and the mobile rendering view.
- Remove the meta-keywords tag from the page: Google explicitly says it ignores that tag. Natural phrases in useful titles, headings and visible explanations matter more.

### AI-search crawling

OpenAI documents separate crawler controls:

- `OAI-SearchBot` is used to surface pages in ChatGPT search.
- `GPTBot` is used for possible model-training collection.

The settings are independent. If the goal is visibility in ChatGPT search, the website owner can allow `OAI-SearchBot` in the site's root `robots.txt`; the separate decision about `GPTBot` should be made deliberately. Do not blindly copy a robots file before the final hosting domain is known: robots rules must be published at the correct site root.

[Bing's current webmaster guidelines](https://www.bing.com/webmasters/help/bing-webmaster-guidelines-30fba23a) also describe crawlability, URL discovery and content clarity as relevant to its search and AI grounding experiences. There is no special hidden “AI keyword” that guarantees citations.

## 8. Earn qualified attention, not empty traffic

Prioritize places where the result is genuinely useful:

- Link the related-work note and proof from relevant mathematical discussions when they answer a real question.
- Invite criticism of the theorem and examples from algebra / non-associative algebra communities, rather than posting generic “please star my repo” messages.
- When the project reaches a stable version, create a tagged GitHub release and enable Zenodo's GitHub integration so a specific snapshot can receive a DOI.
- Consider a scholarly preprint only after the author has produced and reviewed a complete, original mathematical manuscript with a serious bibliography. A repository README is not a substitute for a paper.
- Keep a short changelog and version tags so citations refer to stable mathematical definitions.

## 9. Measurement

After the public site is live, track:
- index coverage for the home page and theorem page;
- impressions and clicks for branded versus non-branded queries;
- search terms that generate impressions but few clicks;
- which page receives the first visit;
- external referral sources and GitHub clone / star activity;
- mobile usability and page performance.

Review the search terms after enough impressions accumulate. Do not rewrite pages every day based on noise. A niche mathematical project benefits more from the right researchers and citations than from a large number of unrelated visits.

## 10. Suggested order

**Now:** accurate related-work positioning, keyword-aware README, favicon, FAQ, GitHub topics and social preview.

**After merge:** choose a license, create a stable release, and publish the static site.

**After deployment:** configure Search Console and Bing Webmaster Tools, submit the sitemap, and make the deliberate crawler-policy choice.

**Once the theorem and paper are mature:** publish a citable research note and connect the software release to a DOI.


## 11. Implementation status

The following discovery infrastructure is now present on the review branch:

- Dedicated static pages: model, theorem, examples, evidence, related work, formalization, and FAQ.
- Shared mobile-responsive styles in `site.css`.
- A custom three-sign SVG favicon.
- A 1280×640 social-preview artwork source in `social-preview.svg`; a 1280×640 PNG export is also available in the project handoff.
- `sitemap.xml` listing the public page URLs.
- `robots.txt` allowing general crawlers and explicitly allowing `OAI-SearchBot`.
- `llms.txt` providing a compact, linked project description. This is an optional, emerging convention, not a guarantee that any AI system will ingest or cite the site.
- A GitHub Actions deployment workflow at `.github/workflows/pages.yml`. It builds the social preview PNG from the SVG and deploys the static files when changes reach `main`.

**Still requires repository-owner action:** select **Settings → Pages → Build and deployment → Source → GitHub Actions**. The workflow is in the branch but does not publish the site until this setting is selected and the branch is merged. The repository's own social preview image must also be uploaded separately under **Settings → Social preview**; GitHub's settings UI accepts PNG, JPG or GIF, not SVG.

After the site is live, verify ownership in Search Console and Bing Webmaster Tools, submit the sitemap, and inspect actual query reports. Do not infer indexing or traffic merely from the presence of the files. The `OAI-SearchBot` rule permits crawling for ChatGPT Search; it does not guarantee appearance. No separate `GPTBot` policy is declared here.
