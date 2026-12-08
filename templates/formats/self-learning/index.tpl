<!doctype html>
<html lang="%%LANGUAGE%%">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%%COURSE-TITLE-PLAIN%%</title>
<link rel="stylesheet" href="assets/course.css">
</head>
<body class="index %%IF SCORM%%is-scorm%%ENDIF%%">
<main class="index-main">
  <header class="hero">
    <p class="eyebrow">%%T-OVERVIEW%% · %%TOTAL-HOURS%% h%%IF ECTS%% · %%ECTS%% ECTS%%ENDIF%% · %%UNIT-COUNT%% %%T-UNITS%%</p>
    <h1>%%COURSE-TITLE%%</h1>
    <p class="lede">%%COURSE-SUBTITLE%%</p>
    <div class="prose">%%COURSE-DESCRIPTION%%</div>
    <div class="audience"><strong>%%T-AUDIENCE%%</strong>%%AUDIENCE%%</div>
  </header>
  <ol class="unit-cards">
%%UNIT-CARDS%%
  </ol>
  <section class="prose">
    <h2>%%T-COMPETENCIES%%</h2>
    %%COMPETENCY-LIST%%
  </section>
  <section class="prose stacked">
    <h2>%%T-HOW-EVALUATED%%</h2>
    %%STACKED%%
  </section>
  <details class="descriptor prose">
    <summary>%%T-DESCRIPTOR%%</summary>
    %%DESCRIPTOR%%
  </details>
  <footer class="page-foot">
    <button type="button" class="portfolio-btn">%%T-DOWNLOAD-PORTFOLIO%%</button>
    <p class="small">%%T-PORTFOLIO-HINT%%</p>
    <p class="small stamp">%%STAMP%% · %%BUILD-DATE%%</p>
  </footer>
</main>
<script type="application/json" id="mc-data">%%DATA-JSON%%</script>
%%IF SCORM%%<script src="assets/scorm12.js"></script>%%ENDIF%%
<script src="assets/course.js"></script>
</body>
</html>
