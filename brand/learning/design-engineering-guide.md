# Design Engineering Field Guide (sent by Zayn)

Source: "The Design Engineering Field Guide", curated by Ioana Teleanu (UX Goodies), https://docs.google.com/document/d/1cge5ckLom4hqO3dm9frdFvyQD41p6k_LM0jPv1Debk4/mobilebasic
Design engineering: designing interfaces and building them in code yourself, so nothing gets lost between mockup and product. Every site and app we make sits here.

## Where each resource enters our workflow
| Stage | Resource | We use it for |
|---|---|---|
| Kickoff research | Devouring Details, https://devouringdetails.com/ (Rauno Freiberg) | how interactions should feel: hover, press, drag, feedback |
| Kickoff research | Interface Craft, https://interfacecraft.dev/ (Josh Puckett) | uncommon care in small details |
| Layout and visual decisions | Refactoring UI, https://refactoringui.com/ | hierarchy, spacing, colour and depth heuristics |
| Motion | Emil Kowalski, https://emilkowal.ski/ and https://animations.dev/ | easing, timing, interruptible motion (emil skills already installed) |
| Motion build | Motion, https://motion.dev/ and GSAP, https://gsap.com/ | the libraries we animate with (gsap skills installed) |
| Components | shadcn/ui, https://ui.shadcn.com/ | component structure we restyle (shadcn skill installed) |
| Accessibility | React Aria, https://react-spectrum.adobe.com/react-aria/ | accessible behaviour for menus, dialogs, comboboxes |
| Accessibility | Practical Accessibility, https://practical-accessibility.today/ (Sara Soueidan) | screen readers, focus, real a11y beyond contrast |
| CSS craft | Josh W. Comeau, https://www.joshwcomeau.com/ and Kevin Powell, https://www.kevinpowell.co/ | layout, responsive CSS, animation in CSS |
| Reference | MDN, https://developer.mozilla.org/en-US/docs/Learn_web_development and CSS-Tricks, https://css-tricks.com/ | standards and techniques |
| Experiments | Codrops, https://tympanus.net/codrops/ | creative frontend demos for our Lab |
| Systems | Storybook, https://storybook.js.org/tutorials/ | component-driven builds for client design systems |
| Culture and sweep | Interfaces, https://interfaces.dev/; Design Engineers, https://designengineers.org/resources; DesEngs, https://desengs.com/ | fresh work to study during the daily sweep |
| Learning the role | AI Goodies article, Design Discipline 101, Google UX Engineering, Vercel design engineering, d×e (designengineer.xyz), Frontend Masters Design to Code, Honest UX Talks podcast | background on the discipline |
| Jobs and market | https://designengineer.io/ | what companies expect and pay for design engineering (useful for our pricing and positioning) |

## Rules we take now
1. Design and code are one job: build real screens in code, never hand off flat mockups alone.
2. Before a site or app ships, check it against Devouring Details and Interface Craft: every interactive element has hover, press, focus and disabled states, and motion that can be interrupted.
3. Accessibility is behaviour too: keyboard paths, focus order and screen-reader names (React Aria patterns, Sara Soueidan), not only contrast.
4. Refactoring UI heuristics run in preflight: hierarchy by weight and colour before size, spacing from a scale, fewer borders, shadows that make sense.
