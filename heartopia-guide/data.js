// Heartopia reference data. Every entry carries a source label so nothing here is invented.
// Updated: 2026-12-12

const HOBBIES = [
  {name:"Fishing", icon:"🎣", unlock:"Tutorial (Vanya, Fishing Village)", who:"Vanya",
   pays:"Steady early income; the base for cooking ingredients.", note:"Unlocked for everyone — no ticket needed.", tag:"starter"},
  {name:"Gardening", icon:"🌱", unlock:"Early D.G. levels (Blanc)", who:"Blanc",
   pays:"Crops feed cooking; passive income while you do other things.", note:"Plant crops before logging off — they grow in real time.", tag:"starter"},
  {name:"Cooking", icon:"🍳", unlock:"D.G. 5–6, chosen at the café (Massimo)", who:"Massimo",
   pays:"Widely reported as the best money maker — cooked dishes sell for multiples of raw ingredients.", note:"If you get one choice, most guides say take this.", tag:"money"},
  {name:"Bug Catching", icon:"🦋", unlock:"D.G. 5–6, chosen", who:"—",
   pays:"Collectibles and event turn-ins.", note:"Shares the same choice slot as Cooking — pick one first.", tag:"optional"},
  {name:"Birdwatching", icon:"🔭", unlock:"D.G. 5–6, chosen", who:"—",
   pays:"Album completion and collection rewards.", note:"Same choice slot as Cooking.", tag:"optional"},
  {name:"Cat Care", icon:"🐱", unlock:"D.G. 12 (Mrs. Joan)", who:"Mrs. Joan",
   pays:"Pets and pet-related rewards.", note:"Opens before Dog Care.", tag:"late"},
  {name:"Dog Care", icon:"🐶", unlock:"D.G. 12 (Mrs. Joan), after Cat Care", who:"Mrs. Joan",
   pays:"Pets and pet-related rewards.", note:"Requires Cat Care first.", tag:"late"}
];

const CODES = [
  {code:"MANAGE1205", reward:"Moonlight Crystal ×100", expires:"2027-01-03", src:"gamingonphone"},
  {code:"HATOWINTER", reward:"Moonlight Crystal ×100", expires:"2027-01-03", src:"gamingonphone / heartopia.life"},
  {code:"BESTWISH26", reward:"Moonlight Crystal ×100", expires:"2027-01-03", src:"gamingonphone"},
  {code:"k4m7a2r9q6n3", reward:"Wishing Star ×3, Repair Kit ×3, Growth Booster ×10", expires:"2027-02-05", src:"gamingonphone / heartopia.life"},
  {code:"q4m8n6a3r1", reward:"Repair Kit ×5, Growth Booster ×10, Wishing Star ×3", expires:"No posted expiry", src:"Dexerto"},
  {code:"r7a5k2m8q9", reward:"Repair Kit ×5, Growth Booster ×10, Wishing Star ×3", expires:"No posted expiry", src:"Dexerto"}
];

const EXPIRED = ["keepsmiling2026","heartopiaplaytime","sweetgift314u","38bloom2026","SPRINGFEST2026",
  "heartopia10m","lifewithline","happy2026","heartopia0108","mylittlepony","finaltest","specialgift0103"];

const MILESTONES = [
  {dg:"1", what:"Fishing unlocks (Vanya, Fishing Village)", src:"heartopiawiki.org / heartopia.xin"},
  {dg:"2–3", what:"Gardening unlocks (Blanc); early home plot expands", src:"heartopia.xin / heartopia.party"},
  {dg:"5", what:"Pick one: Cooking, Bug Catching or Birdwatching", src:"heartopia.party / heartopia.xin"},
  {dg:"6", what:"More home plots; vehicle system reported at this tier", src:"heartopia.xin / heartopiawiki.org"},
  {dg:"8", what:"Blueprints & co-build; more plots", src:"heartopia.xin"},
  {dg:"12", what:"Cat Care, then Dog Care (Mrs. Joan)", src:"heartopiawiki.org / heartopia.gg"},
  {dg:"14–16", what:"Painting mode, book writing, larger plot count", src:"heartopia.xin"}
];
