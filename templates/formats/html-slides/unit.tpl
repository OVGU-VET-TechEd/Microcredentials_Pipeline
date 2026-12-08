<!doctype html>
<html lang="%%LANGUAGE%%">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%%UNIT-ID%% · %%UNIT-TITLE-PLAIN%% – %%COURSE-TITLE-PLAIN%%</title>
<link rel="stylesheet" href="assets/deck.css">
</head>
<body>
<main class="deck" aria-live="polite">

<section class="slide slide--title">
  <p class="eyebrow">%%T-UNIT%% %%UNIT-INDEX%% / %%UNIT-COUNT%% · %%UNIT-HOURS%% h</p>
  <h1>%%UNIT-TITLE%%</h1>
  <p class="lede">%%COURSE-TITLE%%</p>
  <div class="intro">%%UNIT-INTRO%%</div>
</section>

<section class="slide">
  <p class="eyebrow">%%UNIT-ID%%</p>
  <h2>%%T-LEARNING-OUTCOMES%%</h2>
  <div class="body">%%OUTCOMES%%</div>
</section>

%%BLOCKS%%
%%IF SOURCES%%
<section class="slide slide--sources" id="sources">
  <h2>%%T-SOURCES%%</h2>
  <div class="body small">%%SOURCES%%</div>
</section>
%%ENDIF%%
</main>
<footer class="deck-bar">
  <span class="deck-stamp">%%STAMP%%</span>
  <span class="deck-count"></span>
  <span class="deck-progress"><span></span></span>
</footer>
<script src="assets/deck.js"></script>
</body>
</html>
