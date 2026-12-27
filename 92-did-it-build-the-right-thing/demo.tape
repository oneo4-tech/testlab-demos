# Records the terminal demo of 92-did-it-build-the-right-thing. Run from this folder: vhs demo.tape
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
Type "setopt interactivecomments && alias pytest='uv run -q --with pytest python -m pytest -p no:cacheprovider --tb=no --no-header' && alias clinic='python3 -m demo.clinic' && export PS1='%F{green}testlab%f $ ' && c=1 && zshaddhistory() { [[ $1 == '#'* ]] && c=1 || c=0; } && precmd() { (( c )) || echo; } && clear" Enter
Show
Sleep 300ms
# scene: done
Type "# report from the agent" Enter
Sleep 800ms
Type@25ms "clinic report" Sleep 300ms Enter
Sleep 3s
Type "# twelve tests" Enter
Sleep 800ms
Type@25ms "pytest -q tests/test_ai.py" Sleep 300ms Enter
Sleep 3s
Type "# the agent says done" Enter
Sleep 800ms
Type@25ms "clinic done" Sleep 300ms Enter
Sleep 3s
# scene: agent tests
Type "# what the agent tested" Enter
Sleep 800ms
Type@25ms "pytest -q tests/test_ai.py" Sleep 300ms Enter
Sleep 3s
Type "# phone, cancelled, past" Enter
Sleep 800ms
Type@25ms "pytest -v tests/test_ai.py -k 'phone or cancelled or past'" Sleep 300ms Enter
Sleep 3s
Type "# failed send retried" Enter
Sleep 800ms
Type@25ms "pytest -v tests/test_ai.py -k retried" Sleep 300ms Enter
Sleep 3s
# scene: what is it for
Type "# question one" Enter
Sleep 800ms
Type@25ms "clinic ask 1" Sleep 300ms Enter
Sleep 2s
Type "# appointment and reminder times" Enter
Sleep 800ms
Type@25ms "clinic remind-time" Sleep 300ms Enter
Sleep 3s
Type "# clinic goal" Enter
Sleep 800ms
Type@25ms "clinic goal" Sleep 300ms Enter
Sleep 3s
Type "# after the fix" Enter
Sleep 800ms
Type@25ms "clinic remind-time --fixed" Sleep 300ms Enter
Sleep 3s
Type "# test for the goal?" Enter
Sleep 800ms
Type@25ms "grep -ci goal tests/test_ai.py" Sleep 300ms Enter
Sleep 3s
# scene: who uses it
Type "# question two" Enter
Sleep 800ms
Type@25ms "clinic ask 2" Sleep 300ms Enter
Sleep 2s
Type "# patients and email addresses" Enter
Sleep 800ms
Type@25ms "clinic reach" Sleep 300ms Enter
Sleep 3s
Type "# never reached by email" Enter
Sleep 800ms
Type@25ms "clinic reach --unreached" Sleep 300ms Enter
Sleep 3s
Type "# after the fix" Enter
Sleep 800ms
Type@25ms "clinic reach --fixed" Sleep 300ms Enter
Sleep 3s
# scene: when it goes wrong
Type "# question three" Enter
Sleep 800ms
Type@25ms "clinic ask 3" Sleep 300ms Enter
Sleep 2s
Type "# doctor cancels the slot" Enter
Sleep 800ms
Type@25ms "clinic cancel" Sleep 300ms Enter
Sleep 3s
Type "# message to the patient" Enter
Sleep 800ms
Type@25ms "clinic inbox" Sleep 300ms Enter
Sleep 3s
Type "# after the fix" Enter
Sleep 800ms
Type@25ms "clinic inbox --fixed" Sleep 300ms Enter
Sleep 3s
# scene: harm
Type "# question four" Enter
Sleep 800ms
Type@25ms "clinic ask 4" Sleep 300ms Enter
Sleep 2s
Type "# lock screen" Enter
Sleep 800ms
Type@25ms "clinic lockscreen" Sleep 300ms Enter
Sleep 3s
Type "# full text on the lock screen" Enter
Sleep 800ms
Type@25ms "grep -n booking.department demo/reminders.py" Sleep 300ms Enter
Sleep 3s
Type "# after the fix" Enter
Sleep 800ms
Type@25ms "clinic lockscreen --fixed" Sleep 300ms Enter
Sleep 3s
# scene: worked
Type "# question five" Enter
Sleep 800ms
Type@25ms "clinic ask 5" Sleep 300ms Enter
Sleep 2s
Type "# twelve tests passed" Enter
Sleep 800ms
Type@25ms "pytest -q tests/test_ai.py" Sleep 300ms Enter
Sleep 3s
Type "# not measured" Enter
Sleep 800ms
Type@25ms "clinic measure" Sleep 300ms Enter
Sleep 3s
Type "# after the fix" Enter
Sleep 800ms
Type@25ms "clinic measure --fixed" Sleep 300ms Enter
Sleep 3s
# scene: ask the agent
Type "# ask the agent the five questions" Enter
Sleep 800ms
Type@25ms "head -5 demo/agent-answers.txt" Sleep 300ms Enter
Sleep 3s
Type "# what it does not know" Enter
Sleep 800ms
Type@25ms "tail -5 demo/agent-answers.txt" Sleep 300ms Enter
Sleep 3s
