export type ModelId = "pocket" | "bench" | "lab"
export const MODELS: { id: ModelId; iw: number; name: string; price: number; img: string; digits: number; tagline: string; alt: string; rows: [string, string][] }[] = [
  { id: "pocket", iw: 34.1, name: "Pocket", price: 79, img: "/img/pocket.webp", digits: 1, tagline: "For a bag. Two buttons, one display.", alt: "Tare Pocket, a small black scale with a steel pan.", rows: [["Capacity", "200 g"], ["Resolution", "0.1 g"], ["Pan", "Steel, 98 mm"], ["Draft shield", "No"], ["Power", "USB-C"]] },
  { id: "bench", iw: 62.0, name: "Bench", price: 129, img: "/img/bench.webp", digits: 1, tagline: "For a counter. Reads when the pan is still.", alt: "Tare Bench, a wide black scale with a brushed steel pan.", rows: [["Capacity", "1,000 g"], ["Resolution", "0.1 g"], ["Pan", "Steel, 230 mm"], ["Draft shield", "No"], ["Power", "USB-C"]] },
  { id: "lab", iw: 61.2, name: "Lab", price: 249, img: "/img/lab.webp", digits: 2, tagline: "For small amounts. A glass shield keeps air off the pan.", alt: "Tare Lab, a black scale with a glass draft shield over a round steel pan.", rows: [["Capacity", "600 g"], ["Resolution", "0.01 g"], ["Pan", "Steel, 152 mm"], ["Draft shield", "Glass"], ["Power", "USB-C"]] },
]
export const eur = (n: number) => `€${n.toLocaleString("en-US")}`
