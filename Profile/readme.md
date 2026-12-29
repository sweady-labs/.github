<p><picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="tafel-still.webp">
  <img src="tafel.webp" width="100%" alt="An LED board reading sweady labs. It cycles through a ringed planet, a frozen city under northern lights, attention arcs between tokens, a wafer being exposed and a house at dusk.">
</picture></p>

A one-person workshop in Germany. I build things to find out how they work, and most of them end up in a browser, in Blender or on a Raspberry Pi. The board above is modelled on the LED matrix in my hallway. This is what it is showing:

<table>
<tr>
<td width="42%"><img src="weltall.webp" width="100%" alt="Ringed planet with a moon, drawn in LEDs"></td>
<td>

### Space you can fly through

A solar system in the browser, with the planets where they really are tonight. Getting to the Moon takes a proper transfer orbit. After landing, you get out and walk.

`Three.js` `WebGPU` `orbital mechanics`

</td>
</tr>
<tr>
<td><img src="eisstadt.webp" width="100%" alt="Snowy city with a TV tower under northern lights, drawn in LEDs"></td>
<td>

### Worlds to wander around in

A frozen city, far in the future. Nothing to fight and no timer, just streets to explore and people to talk to.

`Three.js` `Blender` `Python`

</td>
</tr>
<tr>
<td><img src="attention.webp" width="100%" alt="Arcs connecting one token to the tokens before it, drawn in LEDs"></td>
<td>

### Language models, opened up

What happens between a prompt and the next word, as 3D scenes you can step through. The numbers in them come from a real GPT-2, not from a drawing.

`transformers` `local models` `AI agents`

</td>
</tr>
<tr>
<td><img src="chip.webp" width="100%" alt="Wafer being exposed die by die, drawn in LEDs"></td>
<td>

### From sand to chip

Photolithography as one long camera move: quartz goes in, a packaged chip comes out. The whole scene is built by script, not by hand.

`Blender` `Python`

</td>
</tr>
<tr>
<td><img src="zuhause.webp" width="100%" alt="House at dusk with lit rooms and a small server, drawn in LEDs"></td>
<td>

### A house that keeps its data

Dashboards, documents, backups and a hallway mirror, all running on a Raspberry Pi at home instead of in someone else's cloud.

`Raspberry Pi` `Django` `CircuitPython`

</td>
</tr>
</table>

### Take something home

Most of the workshop is private. These two are open:

- **[CircuitpyRGBMatrixS3](https://github.com/sweady-labs/CircuitpyRGBMatrixS3)** runs the real LED matrix: clock, messages, games that play themselves, and a web page to control it from your phone.
- **[JobMatchAI](https://github.com/sweady-labs/JobMatchAI)** is an n8n workflow that drafts a cover letter from your profile and a job posting.

Questions, or building something similar? [Find me on LinkedIn](https://www.linkedin.com/in/enrico-schmidt/).

<sub>The board is 5,120 simulated LEDs, drawn by <a href="../tools/led_tafel.py">one Python script</a>.</sub>
