<!doctype html>
<html lang="%%LANGUAGE%%">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%%UNIT-ID%% · %%UNIT-TITLE-PLAIN%% – %%COURSE-TITLE-PLAIN%%</title>
<link rel="stylesheet" href="assets/course.css">
</head>
<body class="%%IF SCORM%%is-scorm%%ENDIF%%">
<header class="topbar">
  <a class="home" href="index.html">%%COURSE-TITLE%%</a>
  <div class="progress" role="progressbar" aria-label="%%T-PROGRESS%%"><span class="bar"></span></div>
  <span class="progress-label"></span>
</header>
<div class="layout">
  <nav class="sidebar" aria-label="%%T-UNITS%%">
    <ol class="units-nav">
%%UNITS-NAV%%
    </ol>
    <ol class="toc"></ol>
  </nav>
  <main>
    <header class="unit-head">
      <p class="eyebrow">%%T-UNIT%% %%UNIT-INDEX%% / %%UNIT-COUNT%% · %%UNIT-HOURS%% h</p>
      <h1>%%UNIT-TITLE%%</h1>
      <div class="lede">%%UNIT-INTRO%%</div>
      <div class="unit-meta">
        <div><h2>%%T-LEARNING-OUTCOMES%%</h2>%%OUTCOMES%%</div>
        <div><h2>%%T-COMPETENCIES%%</h2>%%COMPETENCIES%%</div>
      </div>
    </header>
%%BLOCKS%%
    <section class="assessment" id="assessment">
%%ASSESSMENT%%
    </section>
%%IF SOURCES%%
    <section class="sources-list" id="sources">
      <h2>%%T-SOURCES%%</h2>
%%SOURCES%%
    </section>
%%ENDIF%%
    <nav class="pager">
      %%IF PREV-HREF%%<a class="prev" href="%%PREV-HREF%%">← %%PREV-TITLE%%</a>%%ENDIF%%
      %%IF NEXT-HREF%%<a class="next" href="%%NEXT-HREF%%">%%NEXT-TITLE%% →</a>%%ENDIF%%
    </nav>
    <footer class="page-foot">
      <button type="button" class="portfolio-btn">%%T-DOWNLOAD-PORTFOLIO%%</button>
      <p class="small">%%T-PORTFOLIO-HINT%%</p>
      <p class="small stamp">%%STAMP%% · %%BUILD-DATE%%</p>
    </footer>
  </main>
</div>
<script type="application/json" id="mc-data">%%DATA-JSON%%</script>
%%IF SCORM%%<script src="assets/scorm12.js"></script>%%ENDIF%%
<script src="assets/course.js"></script>
</body>
</html>
