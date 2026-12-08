<section class="block block--%%TYPE%%" id="%%ID%%" data-block="%%ID%%" data-minutes="%%MINUTES%%" data-title="%%TITLE-PLAIN%%">
  <header class="block-head"><span class="block-type">%%T-ACTIVITY%%</span><span class="block-min">%%MINUTES%% %%T-MINUTES%%</span></header>
  <h2>%%TITLE%%</h2>
  <div class="prose">%%BODY%%</div>
  %%IF F-OUTPUT%%<div class="task"><strong>%%T-OUTPUT%%</strong>%%F-OUTPUT%%</div>%%ENDIF%%
  <textarea data-save="%%SAVE-KEY%%" data-label="%%TITLE-PLAIN%%" placeholder="%%T-YOUR-ANSWER%%" rows="4"></textarea>
  <label class="done"><input type="checkbox" data-done="%%ID%%"> %%T-MARK-DONE%%</label>
</section>
