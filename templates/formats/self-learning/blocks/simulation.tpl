<section class="block block--%%TYPE%%" id="%%ID%%" data-block="%%ID%%" data-minutes="%%MINUTES%%" data-title="%%TITLE-PLAIN%%">
  <header class="block-head"><span class="block-type">%%T-SIMULATION%%</span><span class="block-min">%%MINUTES%% %%T-MINUTES%%</span></header>
  <h2>%%TITLE%%</h2>
  <ol class="poe">
    <li class="poe-step"><h3>%%T-PREDICT%%</h3>%%F-PREDICT%%
      <textarea data-save="%%SAVE-KEY%%:predict" data-label="%%TITLE-PLAIN%% – %%T-PREDICT%%" placeholder="%%T-YOUR-PREDICTION%%" rows="3"></textarea></li>
    <li class="poe-step"><h3>%%T-OBSERVE%%</h3>%%F-OBSERVE%%
      <figure class="sim"><iframe src="%%SIM-SRC%%" title="%%SIM-TITLE%%" style="height:%%SIM-HEIGHT%%px" loading="lazy"></iframe>
        <figcaption>%%SIM-TITLE%% · <a href="%%SIM-SRC%%" target="_blank" rel="noopener">%%T-OPEN-FULLSCREEN%% ↗</a></figcaption></figure>
      <textarea data-save="%%SAVE-KEY%%:observe" data-label="%%TITLE-PLAIN%% – %%T-OBSERVE%%" placeholder="%%T-YOUR-OBSERVATION%%" rows="3"></textarea></li>
    <li class="poe-step"><h3>%%T-EXPLAIN%%</h3>%%F-EXPLAIN%%
      <textarea data-save="%%SAVE-KEY%%:explain" data-label="%%TITLE-PLAIN%% – %%T-EXPLAIN%%" placeholder="%%T-YOUR-EXPLANATION%%" rows="4"></textarea></li>
  </ol>
  %%IF F-PARAMS%%<div class="prose small">%%F-PARAMS%%</div>%%ENDIF%%
  <details class="fallback"><summary>%%T-FALLBACK%%</summary>%%F-FALLBACK%%</details>
  <label class="done"><input type="checkbox" data-done="%%ID%%"> %%T-MARK-DONE%%</label>
</section>
