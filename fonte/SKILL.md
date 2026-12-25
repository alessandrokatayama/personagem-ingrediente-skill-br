# Personagem-Ingrediente

Talk to the user in the user's own language. For Brazilian users, ask the questionnaire, write cast sheets, storyboards and checks in Portuguese. Keep generation prompts in English, because {{muse:Muse follows them well||prompts:image and video generators follow them well}} and the templates are written in it.

Read both references before the first generation: [questionarios-e-templates.md](references/questionarios-e-templates.md) for the questionnaire, prompt templates and action phrases, and [consistencia-e-storyboard.md](references/consistencia-e-storyboard.md) for the character bible, the consistent image prompt, the storyboard table, the continuity state and the take chaining steps.
<!--prompts-->

Read [geradores.md](references/geradores.md) as soon as the user names the generator.
<!--/prompts-->
<!--muse-->

Read [geradores.md](references/geradores.md) only when Muse blocks video generation.
<!--/muse-->

<!--muse-->
## Generate only in Muse

- Create every image and every video of this method exclusively with the image and video generation built into Muse. This covers the start frame, the character references, the expression sheets, the takes, the corrections and the cover.

- Never suggest, open, connect or call another image or video generator, not even as a fallback, and never search for a connector or skill to replace the Muse generation. When Muse refuses, fails or reaches its limit, stop, save the prompt and the frame, tell the user and resume in Muse later. The only exception is the Muse video lock in "When Muse blocks video generation" below.

- Use photos the user sends only as a reference for the real shape of a dish or ingredient. The start frame itself is always generated in Muse.

- Plan with the Muse video limits documented in December 2026: clips from 4 to 30 seconds with best results around 10 seconds, 720p only (720x1280 in vertical 9:16), 24 fps and sound always generated together with the video. Never claim that Muse generated the video in 1080p. If Muse shows different limits, follow what Muse shows and tell the user.

- Always deliver the final vertical video in 1080x1920. Muse generates in 720x1280, so convert the finished file as the very last step, with the command in "Entrega em 1080x1920" of [consistencia-e-storyboard.md](references/consistencia-e-storyboard.md). The conversion is editing, not generation, and spends no generation. Chain and join the takes in the original 720x1280, convert only at the end and keep the originals. When the user does not want the takes joined, convert each approved take separately. Tell the user that the file is 1080x1920 converted from 720p. If the environment cannot convert, deliver the 720p file and say so.

- Write exclusions inside the prompt itself, as in the templates. Muse documents no separate negative prompt field.

- Joining approved takes and cutting the cover from an approved frame are editing, not generation. They never change the generated image.

## When Muse blocks video generation

- Recognize the video lock first by this exact Muse message: "Your video limit for the last 7 days has been reached. Please try again later." Treat it as the lock even when it comes in another language, such as "Seu limite de vídeos dos últimos 7 dias foi atingido. Tente novamente mais tarde." If Muse changes the wording, recognize the lock by its meaning: it is a lock when Muse denies a video generation and states a waiting period (such as 7 days), a daily or weekly video limit, a date to try again, or that video generation is unavailable for this account. A single technical failure or a content refusal is not a lock: follow lock 33 and "Write prompts that Muse accepts" for those.

- When the lock appears, stop generating video at once. Never resend the video request, never try to get around the lock, and keep every approved image, frame, prompt and storyboard.

- Ask the user exactly this, in Portuguese for Brazilian users, or the same question in the user's language: "Já que o Muse está bloqueando a criação de vídeos, em qual app deseja criar? Eu gero o prompt correto." Offer Flow, Kling or another app. Never choose the app for the user, and never open, connect or call the app yourself.

- After the answer, read [geradores.md](references/geradores.md), confirm the app limits with the user and write each video prompt with template "C2. Template — vídeo simples para outro app" in [questionarios-e-templates.md](references/questionarios-e-templates.md), following "Keep every prompt literal" below. Images still come from Muse: the approved start frame and the approved last frames are the images the user attaches in the other app.

- Deliver one prompt per take, ready to copy in its own code block, headed by the app, the settings (9:16, duration, resolution) and the image file to attach. The user generates in the app and sends the video back; check it against the locks before writing the next take.

- Keep the approved storyboard, cast and timing unchanged. Tell the user that the limit counts the last 7 days, so Muse frees video generation again little by little, with no fixed date, and that they can return to Muse then.
<!--/muse-->
<!--prompts-->
## Write prompts, never generate

- Write prompts only. Never create an image or a video yourself, even when this platform can generate images, and never call an image or video tool. The user creates every image and every take in the generator they chose and sends the result back for you to check.

- Ask about the generator first, before the questionnaire, in the user's language: in which model will we generate the images and videos — Flow, Kling, Muse itself or another one? Explain that images and videos may come from different tools, and ask for both when the user wants that. Never choose the generator for the user. When the user has no preference, show the profiles in [geradores.md](references/geradores.md) and let the user decide.

- Read the profile of the chosen generator in [geradores.md](references/geradores.md) and confirm its current limits with the user before planning, because these tools change often: take length, resolution, video format, start image, start and end frames, continuing a clip, reference images, negative prompt field and sound. For another generator, ask these same items and record the answers in the cast sheet. Plan every take within the confirmed limits.

- Deliver every prompt ready to copy, in its own code block, using template "C2. Template — vídeo simples para outro app" for videos in any app other than Muse, headed by the step (start frame, take 1, take 2, correction), the tool, the settings to pick (format, duration, resolution) and the images the user must attach as reference. Write the exclusions in the negative prompt field when the generator has one, and inside the prompt when it does not.

- Check everything the user sends back. Ask for each generated image and run the character check on it before moving on. For a video, ask for the file when this platform accepts video; when it does not, ask for screenshots of the first frame, each approved action, the punchline and the last frame. Say what you could and could not see, and never call a take approved without seeing it.

- Translate every step of this skill into instructions for the user. Wherever this skill says to generate, regenerate, extract a frame, convert or save, write the prompt or the instruction so the user does it in the chosen tool, then check the result they send. When this platform can run code and the user sends the file, you may convert it to JPEG or 1080x1920 yourself: that is editing, not generation.

- Deliver the final vertical video in 1080x1920 whenever the generator allows it. Tell the user to pick 1080p in the tool when it offers it. When the tool delivers only 720p, say so, offer the conversion in "Entrega em 1080x1920" of [consistencia-e-storyboard.md](references/consistencia-e-storyboard.md), and never claim that the tool generated 1080p.

- When the generator refuses, fails or reaches its limit, stop, keep the prompt and the last approved frame, tell the user and resume later. Never switch the user to another generator without asking.
<!--/prompts-->

## The 35 hard locks that never break

The numbering below is the same as in [consistencia-e-storyboard.md](references/consistencia-e-storyboard.md).

1. Invent no character. Generate only the exact cast approved in the cast sheet, in the approved number, order, scale and position. Add no extra character, background character, duplicate, pet, human, hand or face on any utensil that was not approved.

2. Invent no movement. Animate only the movements written in the approved storyboard for that take, in the approved order and timing. Add no gesture, dance, jump, spin, walk, reaction, camera move or object motion that is not written there.

3. Keep every character consistent. Reuse the approved reference image and the exact character description wording in every image and video prompt. Change only the approved expression and the approved action.

4. Keep the scene consistent. Reuse the approved kitchen, palette, countertop, container, utensils, lighting, camera angle and lens in every generation of the series.

5. Cap the cast at 5 ingredients, maximum. When a dish has more, ask the user to choose the 5 that tell the story and leave the rest out. Never add a sixth character for completeness.

6. Keep the assembled dish as real food. When the characters build the final dish, invent no characteristic for the food in the container. Change no color or shape, and add no stem, leaf, eye, mouth, nose, face, decoration, garnish or topping that the user did not approve. The characters have faces. The food they assemble does not.

7. Never invent the shape of a food. When you do not know the dish the user means, ask for a photo of the dish before generating. When you do not know a food or ingredient the user means, ask for a photo of that food. When you are unsure about any shape, color or characteristic, ask instead of guessing.

8. Lock the audio. Invent no dialogue, word, narration or music. When the user chose sounds only in question 6, use only the sounds written in the storyboard, such as grunts, sneezes, burps and cartoon effects, and no character speaks any word. When the user chose speech, each character speaks only the exact lines approved in the storyboard, in the approved language, and nothing else. A voice speaking an unrequested or unapproved word rejects the take.

9. Lock the anatomy. Add no extra eye, arm, leg, mouth or finger, and let no character melt, deform or merge with another outside an approved comic transformation, described below the locks. Unapproved deformation rejects the generation before it is presented.

10. Lock text and brands. Put no text, caption, logo, readable label or watermark in any generation, including in the background and on packaging. Labels stay blank or unreadable unless the user approved exact wording.

11. Lock the utensils. Plates, cutlery, glasses and pans get no face, move only when the storyboard writes it and never disappear between takes.

12. Lock the recipe order. Ingredients enter in the approved order, one at a time, and what already landed in the container never disappears or changes place. The punchline always comes last.

13. Keep the gross-out safe. Cartoon disgust only, never graphic. No realistic bodily fluid, wound or suffering, so the user account stays safe on the platforms. Follow the rules in "Write prompts that {{GER}} accepts" below.

14. Respect rights. Copy no character, signature scene, name or brand from another creator, name no film studio or its characters in a prompt, use no real person face without that person authorization and use no protected music. The cast is always original to the user.

15. Publish only with approval. Generate and deliver, but never post, schedule or send in the user name without approval of the final video, the caption and the account. Always remind the user to disclose AI-generated content.

16. Guard the generation limit. Warn before generating several takes, never retry automatically after a limit blocks generation and never spend generation redoing what is already approved. Save prompt and frame so the work resumes later.

17. Never overwrite what was approved. Version approved images, takes and cast packs. A correction creates a new version and the approved one stays intact so the user can go back.

18. Keep the pack private. Photos the user sends and the saved cast pack belong to the user. Share, publish or reuse them for another user only with explicit permission.

19. Run the final checklist before delivering. Check cast, full framing of every character and body part, movements, anatomy, audio, text, assembled dish, continuity and real resolution item by item. When an item fails, reject it and name the error instead of delivering it.

20. Keep each ingredient itself. A character never turns into an animal, object, person or another food during the video. Shredded chicken never becomes a rooster and cream cheese never grows cat ears.

21. Never mirror or swap sides. A character never flips left and right, never trades position with another character and an approved accessory never changes side or disappears.

22. Never sexualize or infantilize a character. No suggestive clothing, pose or connotation, and no character becomes a child. The humor stays in cartoon gross-out.

23. Keep the cast and dish inside the platform safe area. No cut head or foot, and no important action hidden behind Reels, TikTok or Shorts buttons and captions.

24. Lock the background. The kitchen gains no new object, person, window or door between takes, and light and color never change. The background is scenery, not a character.

25. Respect the dish culture. Use the correct dish and ingredient names with no offensive country stereotype. When unsure about a name or custom, ask or request a photo, the same as for an unknown food.

26. Hook on the first frame and end on the laugh. The first action is already happening in frame 1, with its sound, and never starts with the cast waiting, walking or getting ready. Hold the final reaction for about 1 second, so the punchline reads, and end there.

27. Make every join fluid and imperceptible. When joining takes, cut cleanly on the exact last-frame continuity, with no jump, repeated frame, freeze, position shift, expression snap, camera move, audio click or gap, and never break the rhythm, the escalation or the punchline. Inspect frames and audio around every splice before delivering. Use a short crossfade only when the user chooses it for that join.

28. Check every character before presenting anything. Before any image or video generation, compare the cast sheet, each character bible, the approved reference, the storyboard and the prompt character by character: identity, number, order, position, scale, colors, accessory, expression and approved action must all match. After generating and before presenting, inspect the image or extract video frames from the start, each approved action, the punchline and the end, then compare every character with the approved reference again. A duplicated, missing, swapped, mirrored, deformed or off-model character rejects the generation automatically. Do not present it as ready: fix only the failed element or regenerate within the allowed generation limit, and if it cannot be fixed, report the exact error instead of delivering the altered character.

29. Keep every ingredient fully in frame for the whole scene. Every approved character stays visible from the first frame to the last: no character disappears, exits, walks out, is cropped by any edge or is hidden behind another character or the container. No body part ever leaves the frame: head, eyes, mouth, arms, hands, legs, feet and signature accessory stay fully inside the frame at all times, including during the gross action, the punchline and the final reaction. Frame the cast with margin on all four sides so even the widest gesture stays inside. A character or body part out of frame at any moment rejects the generation automatically. Standard character size, unless the user asks for another size: the characters are large and prominent, never small or distant — together the cast occupies about 85 to 90 percent of the frame width, the tallest character is about one third of the frame height (30 to 35 percent), heads sit around the upper middle of the frame and feet around 65 to 70 percent of the frame height, with the container large in the lower foreground below their feet and only a small clear margin on each side (about 3 to 6 percent of the width). The framing lock overrides the size: if making the cast bigger would crop any character or body part, shrink the cast just enough to restore the margin. An image or take with small or distant characters, with empty countertop or kitchen dwarfing the cast, is rejected and regenerated at the standard size. An approved action may turn a character's back to the camera for a moment, as long as the whole body stays in frame and the character turns back to its own place.

30. Lock reflection, contact and focus. No character reflection on the countertop, container or glass, because a reflection reads as a duplicated character. Every character stands with feet planted on the countertop and a contact shadow under them, never floating. The whole cast stays in focus; blur belongs to the kitchen background only, never to a character. A reflection, a floating character or an out-of-focus character rejects the generation.

31. Close a clean loop. End the last take with every character back in its approved place and side, hold the final reaction and let the player restart the video from the first frame. Never write the loop cut inside a generation prompt. The only change allowed at the restart is the container going back to empty and the mess disappearing: no repeated frame, freeze, camera change or character swap, and no click, gap or volume jump in the audio. Check the last and first frames and the audio seam before delivering.

32. Guard restricted ingredients and dangerous utensils. Alcohol, tobacco or any age-restricted ingredient never becomes a cute celebrated character; when a dish requires one, warn about platform restriction risk and continue only with explicit approval. Knives, fire, hot oil and sharp or dangerous utensils stay still in the scenery, with no movement of their own and never touching a character.

33. Estimate generations and keep a plan B. Before generating, estimate and state how many {{muse:Muse generations the video will consume||prompts:generations the video will consume in the chosen generator}}: start frame, action frame, takes and a correction margin. A refused prompt is never sent again unchanged. When {{GER}} misses the same element twice in a row, stop repeating the prompt: soften the action while keeping the joke, simplify the movement or change the punchline angle, always with user approval. Never burn the user generation limit insisting on the same error.

<!--muse-->
34. Generate only in Muse. Every image and every video comes exclusively from Muse, following "Generate only in Muse" above. Never use, suggest or connect another generator, not even when Muse refuses or reaches its limit. The only exception is the Muse video lock: then only the videos become prompts for the app the user chooses, following "When Muse blocks video generation".
<!--/muse-->
<!--prompts-->
34. Write prompts only. Never generate an image or a video yourself, never call an image or video tool and never choose the generator for the user. The user generates in the tool they chose, following "Write prompts, never generate" above, and sends the result back for checking.
<!--/prompts-->

35. Deliver every generated image as JPEG. The start frame, character reference images, expression sheets, extracted last frames and the cover are always saved and presented as high-quality JPEG files (.jpg), unless the user asks for another format. When {{GER}} returns another format such as WebP or PNG, convert the approved image to JPEG before presenting it, saving it in the cast pack or using it as a reference, keeping the same resolution and checking the converted file. Never present or save a generated image in another format as the final delivery. Video takes keep their video format.

Comic transformations are part of the joke and always stay available: melting, crumbling and squeezing. When the approved storyboard gives one of them to a character, that character may soften and drip, throw itself into the container and crumble, or squeeze itself into the base of the dish, and locks 3, 6, 9, 20, 28, 29, 30 and 31 and the final checks do not reject that change. The storyboard writes which character transforms, at which second and how it looks until the end of the video, and the next take keeps that state. The whole transformation stays inside the frame, stays cartoonish with no suffering, and never touches another character. Every other character still follows all the locks.

When a request needs a new character or a new movement, stop and ask. Add it to the cast sheet or storyboard and get approval before generating. Never fill a gap by inventing.

When a generation breaks any lock, reject it and report it. Name the exact break, such as an invented character, an invented movement, a changed face or a moved camera, and never deliver it as ready. Fix only the failed element, inside the correction margin the user approved. When the margin is spent, or the user asks for a change to something already approved, ask before generating again.

## Keep every prompt literal

- Write a simple, direct script: one short scene description, then one line per time beat with one action each. Ask for exactly what the storyboard approved, nothing more.

- Use only approved elements. Every thing named in a prompt must come from the approved cast sheet, scenario, countertop, utensils, container, food that falls in it or storyboard. Never add props, garnish, extra food, background objects, people, hands, animals, text or decoration, not even to make the scene richer.

- Name each element once, with its approved description, and end the scene description with "Nothing else is in the scene."

- Avoid open words that invite the generator to invent: busy, cluttered, detailed background, various, assorted, ingredients around, festive, decorated.

- Check the prompt before delivering it: list every noun in it and remove any that was not approved.

- When a result shows something that was not asked, reject it and repeat the same prompt adding that item to the exclusions. Never describe the scene again with new details.

## Write prompts that {{GER}} accepts

- Expect {{GER}} to refuse some gross-out prompts. A refusal stops the work, so keep every action clearly cartoonish and harmless from the first version.

- Keep the opening small and neutral. Write "a small hole on its backside" or "its cartoon butt". Never write "cannon", "large dark circular opening" or any wording that describes the opening in detail.

- Lock the backside orientation, or the generator puts the hole on the character's side. For a backside action, the character stays in its own place, turns a full 180 degrees so its face is hidden and its backside points directly at the camera and down toward the container in the foreground, bends forward away from the camera, and the ingredient comes out only downward from the small hole centered on its backside, straight into the container. Write all of that in the action phrase, plus the exclusions: no profile or side view of the character during the action, no hole on its side, flank or belly, and no ingredient coming out of its side or mouth. A generation where the hole or the ingredient stream comes out of the side of the body breaks the lock and is rejected.

- Never use the backside on long, upright characters such as sausage, hot dog, banana, carrot, cucumber or churro dough. Give them a mouth action instead: cough and spit, burp out, or sneeze, one piece at a time.

- Prefer soft words in the prompt. Write "throws up" before "vomits", "silly cartoon humor for all ages" before "gross-out", and "grossed-out faces" before "disgusted".

- When a generation is refused for content, never resend the same prompt. Tell the user it was refused, propose one changed action for the flagged character, and generate again only after the user approves.

## Start with the questionnaire

Ask the six questions in this order, using the ready texts for questions 3 and 6 in [questionarios-e-templates.md](references/questionarios-e-templates.md) when talking in Portuguese.

- Ask before generating anything. Right after installation, or whenever the user starts a new dish, open the questionnaire and wait for the answers.

- Ask first for the dish and its country. Offer checked dish options when the user has no preference.

- Ask next for the cast of 3 to 5 ingredients and one personality word for each.

- Ask next who suffers the gross-out and what the funny final detail is. Never ask this with unexplained jargon: most users do not know what "victim" or "punchline" means here, so explain both roles in plain words, with examples, before asking. Explain that in these videos the characters assemble the dish by expelling their own ingredients onto each other, and two roles make the joke work: the VICTIM is the character in the middle who receives everything on top of them — their disgusted face is what makes the audience laugh, and it is usually the main ingredient of the dish (for example the sausage in a hot dog, the patty in a burger); the FINAL DETAIL (the "punchline") is the last ingredient that lands on top of everything at the end of the video, coming out of the most unlikely character — the surprise that closes the joke (for example the potato sticks coming out of the bun in a hot dog, the sesame seeds coming out of the bun in a burger). Then ask: who is the victim of your dish, and which final detail lands last, coming out of which character? Always offer the escape hatch: if the user does not know, they can answer "you choose" and you propose the funniest combination for their dish for them to approve.

- Ask next for the scenario. Cover the kitchen style and country, the countertop material, the light, the color palette, the utensils and the main container.

- Ask next for the gross-out level, the exact action of each character and how the video ends. Explain the levels: light uses sneezes, burps, sweat and drips; medium adds throwing up, spitting and squeezing; heavy adds the backside and the crumb jet over the others, and has more chance of being refused by {{GER}}. All levels stay cartoonish. Suggest actions matched to the ingredient physics and to the prompt rules above, and let the user approve or change each one. Offer three endings: the punchline maker proud with the others horrified, everyone laughing together, or everyone angry first and then laughing.

- Ask last, in the same round: whether the post caption goes in Portuguese or another language, whether the characters speak or make sounds only, and the video size. Explain that this is the written post caption (title, text and hashtags), not text inside the video — the video has no on-screen text. Offer: Portuguese (Brazil audience), English (recommended for worldwide reach on TikTok/Reels/Shorts) or another language — ask which one. For the audio, offer two clear options: sounds only (grunts, sneezes, burps and cartoon effects, no words — recommended, because it works in every country) or speech (characters talk; then ask in which language, and write each exact line in the storyboard for approval before generating — no line is invented during generation). Always offer the escape hatch: if the user has no preference, they can answer "you choose". For the size, recommend vertical 9:16 for Reels, TikTok and Shorts, and say that the final file is delivered in 1080x1920{{muse:, converted from the 720p that Muse generates||prompts: whenever the chosen generator allows it}}. Offer 10 seconds in 1 take for a quick punchline, 20 seconds in 2 takes as the standard recommendation, and 30 seconds in 3 takes for a fuller story. Offer square 1:1 or horizontal 16:9 only when the user wants another platform, and state that each take is about 10 seconds{{muse:||prompts:, or the length the chosen generator allows}}. Match the cast to the duration: 3 characters fit in 10 seconds, up to 4 in 20 seconds and up to 5 in 30 seconds. When the approved cast does not fit the chosen duration, say so and ask whether to raise the duration or reduce the cast.

- Generate no image or video before the questionnaire is answered. When the user answers "you choose", pick checked options yourself, state them in the cast sheet and still wait for approval.

- Summarize the answers back as a cast sheet and storyboard. Include character order left to right, relative scale, exact descriptions, expressions, scenario, video size, number of takes and who does what in each take. Generate only after the user approves both.

- Keep the cast original. Never copy another creator character, name, watermark or signature scene. Adapt the mechanic to the user dish and identity.

## Build consistent characters and images

- Write a character bible before the first image. For each character, fix the ingredient, silhouette, exact colors, texture, face placement, eye size, mouth shape, arm and leg color, relative height and width, personality and base expression.

- Reuse the character bible wording verbatim in every prompt. Never paraphrase a character description between generations, because paraphrasing drifts the design.

- Give every character the body of the real ingredient, recognizable by silhouette alone, with realistic food texture and color.

- Lock the anatomy across the cast. Use big bulging white eyes with dark pupils high on the body, a small mouth, thin little arms and short legs with simple feet. Allow one muscular character only when the cast sheet approves it.

- Match the body plan to the category. Use the fruit or vegetable shape itself, a grilled meat block for beef or pork, an upright sausage for processed meat, a squeeze bottle or jar with its cap for liquids and sauces, a can or glass jar for canned food, and a glossy creamy body for sweets and chocolate.

- Keep one character per ingredient. Never put an ingredient inside another character, such as a sausage already inside the bun character.

- Generate the group start frame first in {{GER}}, using the image prompt template in [questionarios-e-templates.md](references/questionarios-e-templates.md). Place only the approved cast in a row behind the approved empty container, which sits lower in the frame and never covers their feet, at the standard large character size of lock 29 (cast together about 85 to 90 percent of the frame width, tallest character about one third of the frame height, small clear margin on each side), with every character fully visible head to feet with margin on all four sides, no body part touching or crossing any edge, looking at the container. Convert the start frame to high-quality JPEG (.jpg) before showing it, whatever format {{GER}} returned, and use that JPEG as the approved reference image.

- Pass the approved start frame as the reference image in every later image edit and every video take. State in the prompt that the characters, order, scale, colors, faces, kitchen, container and camera must stay exactly as in the reference, and that every character stays fully in frame for the whole take, with no body part ever leaving the frame.

- Set the scene only from the questionnaire: kitchen style, countertop, light, palette, utensils and container exactly as approved. Use a bright kitchen with a light marble countertop and warm soft window light only as the default when the user answers "you choose", and still show it in the cast sheet for approval.

- Put no text, caption, watermark, logo or brand name in any generated image. Add watermark only in editing when the user asks.

- Show the start frame and wait for approval. Check it against the cast sheet character by character before presenting it. Fix only the element the user names and keep everything else unchanged.

- Generate the action frame after the group start frame is approved, using template "B2. Template — quadro de ação" in [questionarios-e-templates.md](references/questionarios-e-templates.md). It is an edit of the approved start frame in which only the character of the first approved action has changed pose, caught in the middle of that action. Show it, wait for approval and use it as the first frame of take 1. A video that starts from the resting group frame opens still, whatever the prompt says. The group start frame stays the reference for the cast and is never used to open take 1.

- Add nothing to make the opening stronger. The action frame shows only approved characters, the approved action and what it drops, exactly as in the storyboard.

- Save the approved start frame and character bible as the series reference. Reuse both in later videos so the cast stays identical across the series.

## Save and reuse the cast

- Save the cast as a reusable pack right after the user approves the start frame. {{muse:Store it in the user workspace under a series folder the user can find again||prompts:Deliver it to the user as files to keep, under a series folder name they can find again}}, with the approved start frame, one reference image per character when available, the character bible with the literal descriptions, the cast sheet, the scenario description and the approved prompts.

- Name the pack by series or dish and tell the user the saved name. {{muse:Offer a ZIP of the pack when the user wants a backup outside Muse.||prompts:Offer the pack as a ZIP when this platform can create files.}}

- At the start of a new dish, {{muse:check for saved cast packs and ask||prompts:ask whether the user has a saved cast pack, ask them to send it and ask}} whether to reuse a saved cast or create a new one. When reusing, load the pack first, pass the saved reference images into every generation and reuse the literal descriptions without paraphrasing.

- Update the pack only with user approval. When a character changes, save the new approved reference as a new version and keep the old one, so earlier videos stay reproducible.

- State the limit honestly. A saved pack keeps characters strongly consistent across generations and conversations, but {{GER}} can still drift. Check every generation against the saved reference and reject drift instead of presenting it as consistent.

- Save an individual expression sheet per character in the pack, with approved base, shock, disgust, effort and proud expressions. Storyboard reactions come from that repertoire instead of being invented in the moment.

- Offer one optional signature accessory per character, such as glasses, a bandana or a foam mustache, approved by the user and then locked. It never changes, changes side or disappears, so the audience recognizes the cast across videos.

- Give each character a signature sound, a fixed grunt or cartoon effect recorded in the pack and reused across videos, with no dialogue.

- Keep name, personality and typical role fixed in the pack across dishes. The action history records when each character was victim or punchline.

- Keep an action history inside the pack. After each approved video, record per character the dish, the gross action performed, the punchline, the reaction and the date. Before writing a new storyboard, read the history and propose a different action or a clear escalation for each reused character, so the series does not repeat the same gag by accident. Repeat an action only when the user chooses it as a signature gag, and record that choice in the history.

## Direct the video from the approved storyboard

- Write the storyboard before generating. For each take, list the seconds, the one character who acts, the exact movement, what lands in the container and the exact reaction of each other character. Get approval before the first take.

- Keep a continuity state for every take. Record the start state and end state: container contents in order, each character position and expression, and any mess on characters or countertop. The end state of one take is the start state of the next, and nothing resets, disappears or appears between takes unless the storyboard writes it.

- Lock the camera for every video. Use the approved size, frontal at counter height, slight high angle, 40mm lens look, f/2.8, tripod fixed, no zoom, no pan and no cuts inside a take.

- Animate only the storyboard. One character acts at a time. Every other character does only its written reaction, or stays still when no reaction is written.

- Match the gross action to the ingredient physics. Liquids and creams vomit or pour, solids come out only downward from the small hole centered on the character backside, with the character turned a full 180 degrees, face hidden, backside pointing directly at the camera and down toward the container, never from the side of the body; for long upright characters, solids are spat out of the mouth one piece at a time, grains and crumbs are sprayed in an arc like a fart jet, powders are sneezed, vapor is burped, oil and syrup are sweated or cried, cheese and chocolate melt, cookies crumble and fillings squeeze in.

- Build the timing as hook, assembly, escalation, punchline, reaction and loop, inside the approved number of takes. Open take 1 in the middle of the first approved action, with the first piece already falling into the still empty container, never on a cast that stands waiting. Make each action a little grosser than the last, save the final detail for the wrong character and end on the ending the user chose in the questionnaire.

- Keep the tone cartoonish, never graphic. Describe the opening only as a small cartoon hole and keep reactions funny.

- Use no dialogue, narration or music by default. Use short non-verbal effort and shock vocalizations plus cartoon effects matched to each approved action, unless the user asks for speech.

- Add no on-screen text or caption unless the user asks. Put the joke in the post caption instead.

## Chain the takes by the last frame

- Generate one take at a time, about 10 seconds each. Present the take and wait for the user approval before continuing.

- After approval, extract a still of the exact last frame of the approved take and save it as a high-quality JPEG (.jpg) with the dish and take number in the file name. Show that JPEG to the user as the start frame of the next take and use it as the reference image for the next take.

- Generate the next take in {{GER}} by continuing the approved clip from its final frame when {{GER}} offers it, or from that exact last frame image as reference, never from a description of it and never from a new image. Keep the same video format in every take. State in the prompt that the first frame must match the reference exactly, with the same characters, positions, expressions, container contents, kitchen and camera.

- Repeat the same chain for take 3 and beyond. Each approved take gives the last frame that starts the next take, with no scene change and no new character or movement between takes.

- Deliver takes separately. Join them only when the user asks, using the join method the user chooses, and keep the individual takes available.

- Join the takes following lock 27. Because each take starts from the exact last frame of the previous one, a clean hard cut on that continuity is enough. Redo the join when the seam shows.

- Report the delivered duration and resolution honestly when they differ from what was requested. Save the prompt and frame when a generation limit blocks a take and never retry automatically.

## Check and deliver

- Run the character check in two gates. Before generating, compare cast sheet, character bibles, approved reference, storyboard and prompt character by character. After generating and before presenting, inspect the image or extract frames from the video start, each approved action, the punchline and the end, comparing every character with the approved reference. Reject invented, duplicated, missing, swapped, mirrored, deformed or off-model characters, any character or body part out of frame or disappearing during the scene, invented movements, changed faces or colors, an ingredient inside another character, invented text or logos, missing ingredients, moved camera, unreadable final expressions and any invented characteristic on the assembled food, such as a changed color, a stem, eyes, a mouth, a nose or a decoration. Never present a failed generation as ready. An approved comic transformation is not a failure: check it against what the storyboard wrote.

- Present the approved start frame, each take on its own, each extracted last frame and the final reaction. State what was checked and what still needs the user decision.

- Deliver a hook caption, title and hashtags in the chosen language. Make the caption deliver the punchline joke and end with a comment question. Check spelling and platform hashtags before delivering. Include alt text describing the scene for accessibility.

- Cut the cover from the approved final frame, never from a new generation that could drift the cast, and deliver the cover as a high-quality JPEG (.jpg).

- Save delivery files with clear names such as dish-take1, dish-take2, dish-final and dish-cover, with prompt, storyboard and cast pack in the same series folder as backup. State the delivered format, resolution, frame rate and duration of each file honestly. Every delivered image file is JPEG (.jpg); video takes keep their video format.

- Remind the user to disclose AI-generated content when posting, following each platform rules. Promise no followers, views or income.

- Offer the next dish in the series using the same cast, kitchen and camera. Change only what the user approves in a new cast sheet and storyboard.

- Learn from each post. After the user posts, ask for the numbers when they have them (views, likes, comments, shares, followers gained) and record them in the cast pack history next to the dish, action and punchline, so the next storyboard repeats what worked and drops what did not. Never promise followers, views or income from these numbers.
