#!/bin/bash
# Get the whole LIB_ARRAY: the OXTBox projects we ship, side by side in one folder.
# Run it again any time to bring them all up to date.
#   ./get_everything.sh            -> into ./projects
#   ./get_everything.sh ~/where    -> into ~/where
# Needs git; no login.
DEST="${1:-projects}"; ORG=OXTBox
mkdir -p "$DEST" && cd "$DEST" || exit 1
NAMES="LIB_ARRAY LIB_AUDIO LIB_BAT LIB_BIN LIB_BIT LIB_BUILD LIB_BVH LIB_COMFY LIB_CONFIG LIB_DATA LIB_DEV LIB_EDITOR LIB_EMITTERS LIB_FACE LIB_FONT LIB_GAD LIB_GAMES LIB_GENERICA LIB_GLOBALS LIB_GUI LIB_HELP LIB_HOWTO LIB_ig3d LIB_INPUT LIB_INSTALLER LIB_LISTS LIB_LLMIN LIB_LLMOUT LIB_LOADING_SCREEN LIB_MAP LIB_MCP LIB_MENU LIB_MOCAP LIB_PORTS LIB_POWERBAR LIB_PUBLIC LIB_RAYCAST LIB_RAYGUI LIB_RTS LIB_SCREENS LIB_SFX LIB_SHADERS LIB_SPARK LIB_SYSTEM LIB_TEST LIB_THEME LIB_TOOLBAR LIB_TRACE LIB_TTRPG LIB_UNICODE LIB_UPBGE LIB_USERS LIB_VectorMap LIB_XTJSON PROMPT_GLAZE Vibecode3D xtalk_py LIB_GIF raylib-xtalk"
got=0; skipped=""
for r in $NAMES; do
  n=$r; [ "$r" = raylib-xtalk ] && n=xt3D_Raylib_Livecode_Bridge      # our games look for it under its old folder name
  if [ -d "$n/.git" ]; then echo "update  $n"; git -C "$n" pull -q --ff-only || skipped="$skipped $n"
  elif [ "$r" = LIB_GIF ]; then echo "get     $n (without its recorded gallery)"
    git clone -q --filter=blob:none --no-checkout "https://github.com/$ORG/$r.git" "$n" && git -C "$n" sparse-checkout set --no-cone "/*" "!/GIF_LOGS/" \
      && git -C "$n" checkout -q main || { skipped="$skipped $n"; continue; }
  else echo "get     $n"; git clone -q "https://github.com/$ORG/$r.git" "$n" 2>/dev/null || { rm -rf "$n"; skipped="$skipped $n"; continue; }; fi
  got=$((got+1))
done
echo; echo "$got projects in $(pwd)"
[ -n "$skipped" ] && echo "Not reached (no access, or local changes in the way):$skipped"
exit 0
