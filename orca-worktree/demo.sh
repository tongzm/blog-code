(
set -eu
lab=$(mktemp -d)
printf 'lab: %s\n' "$lab"
cd "$lab"
git init -q -b main repo
cd repo
git config user.name demo
git config user.email demo@example.org
echo 30 > timeout.txt
git add timeout.txt
git commit -qm base

echo 5 > timeout.txt
echo 60 > timeout.txt
cat timeout.txt
git restore timeout.txt

git worktree add -qb fast ../fast main
git worktree add -qb slow ../slow main
echo 5 > ../fast/timeout.txt
echo 60 > ../slow/timeout.txt
cat timeout.txt ../fast/timeout.txt ../slow/timeout.txt
git -C ../fast add timeout.txt
git -C ../slow diff --name-only
git -C ../slow diff --cached --name-only
)
