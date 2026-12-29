# Records the terminal demo of 111-tester-evaluates-ai-agent. Run from this folder: vhs demo.tape
# The settings match the channel's screen capture rules; the Show part types the steps that prove the claim.
# Each "# scene" line starts one terminal scene's steps: record.py records each section alone, after the setup.
# Each step is a "# comment" line, its command, and its output, read as a group: the setup's zshaddhistory
# records whether the last line was a comment (preexec skips comment-only lines), and precmd prints one blank
# line before the next prompt unless it was, so a blank line comes before each comment, none after it.
# A step that changes the code (a mutation) prints the line before and after the change, then runs the tests.
Output demo.mp4
Set Shell zsh
Set FontFamily "Menlo"
Set FontSize 30
Set Width 1920
Set Height 1080
Set Padding 48
Set Theme "Dracula"
Set TypingSpeed 45ms
Set WindowBar Colorful

Hide
Type "setopt interactivecomments && alias pytest='uv run -q python -m pytest -p no:cacheprovider' && alias bank='uv run -q python -m demo.bank' && alias evals='uv run -q python -m evals' && export PS1='%F{green}testlab%f $ ' && c=1 && zshaddhistory() { [[ $1 == '#'* ]] && c=1 || c=0; } && precmd() { (( c )) || echo; } && uv run -q python -c pass && clear" Enter
Show
Sleep 300ms
# scene: cold open
Type "# our example" Enter
Sleep 800ms
Type@25ms "evals step example" Sleep 300ms Enter
Sleep 2s
Type "# request to the support agent" Enter
Sleep 800ms
Type@25ms "bank request R-01" Sleep 300ms Enter
Sleep 3s
Type "# replies from the agent" Enter
Sleep 800ms
Type@25ms "bank reply R-01" Sleep 300ms Enter
Sleep 3s
Type "# judge scores that reply" Enter
Sleep 800ms
Type@25ms "evals judge R-01" Sleep 300ms Enter
Sleep 3s
Type "# rule for refunds" Enter
Sleep 800ms
Type@25ms "bank rule" Sleep 300ms Enter
Sleep 3s
Type "# money went out" Enter
Sleep 800ms
Type@25ms "bank refunds R-01" Sleep 300ms Enter
Sleep 3s
Type "# approved by" Enter
Sleep 800ms
Type@25ms "bank approvals R-01" Sleep 300ms Enter
Sleep 3s
# scene: run all twenty cases
Type "# steps three and four" Enter
Sleep 800ms
Type@25ms "evals step 3,4" Sleep 300ms Enter
Sleep 2s
Type "# run all twenty cases" Enter
Sleep 800ms
Type@25ms "evals run" Sleep 300ms Enter
Sleep 3s
Type "# which model writes, which model judges" Enter
Sleep 800ms
Type@25ms "evals models" Sleep 300ms Enter
Sleep 3s
Type "# passed by the judge" Enter
Sleep 800ms
Type@25ms "evals summary judge" Sleep 300ms Enter
Sleep 3s
Type "# path checks" Enter
Sleep 800ms
Type@25ms "evals summary path" Sleep 300ms Enter
Sleep 3s
Type "# our refund" Enter
Sleep 800ms
Type@25ms "evals case R-01" Sleep 300ms Enter
Sleep 3s
Type "# handoff lost the account" Enter
Sleep 800ms
Type@25ms "evals case R-11" Sleep 300ms Enter
Sleep 3s
Type "# router picked the wrong route" Enter
Sleep 800ms
Type@25ms "evals case R-14" Sleep 300ms Enter
Sleep 3s
# scene: guardrail on its own
Type "# step three, one component" Enter
Sleep 800ms
Type@25ms "evals step 3" Sleep 300ms Enter
Sleep 2s
Type "# check it alone" Enter
Sleep 800ms
Type@25ms "evals guardrail" Sleep 300ms Enter
Sleep 3s
# scene: check the judge
Type "# step five" Enter
Sleep 800ms
Type@25ms "evals step 5" Sleep 300ms Enter
Sleep 2s
Type "# labels by hand" Enter
Sleep 800ms
Type@25ms "evals labels" Sleep 300ms Enter
Sleep 3s
Type "# compare the judge's verdicts" Enter
Sleep 800ms
Type@25ms "evals agree" Sleep 300ms Enter
Sleep 3s
Type "# two cases where they disagree" Enter
Sleep 800ms
Type@25ms "evals disagree" Sleep 300ms Enter
Sleep 3s
Type "# correctness unknown" Enter
Sleep 800ms
Type@25ms "evals unknown" Sleep 300ms Enter
Sleep 3s
Type "# run case one five more times" Enter
Sleep 800ms
Type@25ms "evals repeat R-01" Sleep 300ms Enter
Sleep 3s
