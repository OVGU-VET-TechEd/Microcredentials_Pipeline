<section class="block block--%%TYPE%%" id="%%ID%%" data-block="%%ID%%" data-minutes="%%MINUTES%%" data-title="%%TITLE-PLAIN%%">
  <header class="block-head"><span class="block-type">%%T-TYPE-MISCONCEPTION%%</span><span class="block-min">%%MINUTES%% %%T-MINUTES%%</span></header>
  <h2>%%TITLE%%</h2>
  <div class="myth-fact">
    <div class="myth"><strong>%%T-MYTH%%</strong>%%F-MYTH%%</div>
    <div class="fact"><strong>%%T-FACT%%</strong>%%F-FACT%%</div>
  </div>
  %%IF BODY%%<div class="prose"><h3>%%T-WHY%%</h3>%%BODY%%</div>%%ENDIF%%
  <label class="done"><input type="checkbox" data-done="%%ID%%"> %%T-MARK-DONE%%</label>
</section>
