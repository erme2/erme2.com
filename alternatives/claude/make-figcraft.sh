#!/bin/sh
# Turns the exported command files into native FigCraft documents. Run on the Mac where figcraft-cli is installed.
cd "$(dirname "$0")" || exit 1
CLI="${FIGCRAFT_CLI:-$HOME/.local/bin/figcraft-cli}"
for n in blueprint blueprint-violet flow circuit whiteboard; do
  echo "== $n"
  "$CLI" run "$n/figcraft/$n.commands.json" --out "$n/$n.figcraft" || exit 1
done
echo "Done: blueprint/blueprint.figcraft, blueprint-violet/blueprint-violet.figcraft, flow/flow.figcraft, circuit/circuit.figcraft, whiteboard/whiteboard.figcraft"
