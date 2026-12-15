// LP1 station, tissue, morphology, example location, function and film chapter (zero based).
const atlas = [
  [
    17,
    "Simple squamous epithelium",
    "Delicate walls outline broad air spaces. The lining is one flat layer.",
    "Lung alveoli",
    "Minimizes the distance for oxygen and carbon dioxide to diffuse.",
    2,
  ],
  [
    18,
    "Simple cuboidal epithelium",
    "A ring of cube-shaped cells with round nuclei surrounds a small lumen.",
    "Kidney tubules",
    "Reabsorbs useful molecules from filtrate and secretes other substances into it.",
  ],
  [
    19,
    "Simple columnar epithelium",
    "Tall cells line a space in a single row. Most oval nuclei sit toward the base.",
    "Small intestine",
    "Absorbs digested nutrients across a large apical surface.",
    1,
  ],
  [
    20,
    "Pseudostratified ciliated columnar epithelium",
    "Nuclei lie at different heights. Every cell touches the basement membrane, but only some reach the free surface.",
    "Trachea",
    "Moves mucus and trapped particles toward the throat with beating cilia.",
  ],
  [
    21,
    "Stratified squamous epithelium",
    "Many layers separate the basal cells from the flat cells at the exposed surface.",
    "Esophagus",
    "Resists abrasion when swallowed food rubs against the lining.",
    3,
  ],
  [
    22,
    "Transitional epithelium",
    "A layered lining has rounded surface cells that flatten when stretched.",
    "Ureter and urinary bladder",
    "Stretches as urine accumulates while maintaining a barrier.",
  ],
  [
    24,
    "Areolar connective tissue",
    "Thick and fine fibers cross in many directions with open space between them.",
    "Beneath the intestinal epithelium",
    "Supports the lining and allows diffusion between cells and nearby capillaries.",
    4,
  ],
  [
    25,
    "Adipose tissue",
    "Large, clear-looking spaces occupy most of each cell. The nuclei lie near the edges.",
    "Beneath the skin and around the kidneys",
    "Stores energy in lipid droplets, cushions organs and slows heat loss.",
  ],
  [
    26,
    "Reticular connective tissue",
    "Delicate, branching dark fibers form a network among many small cells.",
    "Lymph nodes and spleen",
    "Provides a mesh that supports immune cells in lymphatic organs.",
  ],
  [
    27,
    "Dense regular connective tissue",
    "Wavy parallel bundles surround thin, elongated nuclei.",
    "Tendons",
    "Resists pulling along one axis and transfers force from muscle to bone.",
    5,
  ],
  [
    28,
    "Hyaline cartilage",
    "Rounded cells sit in lacunae within a smooth, glassy matrix.",
    "Tracheal rings",
    "Supports the airway while allowing some flexibility.",
  ],
  [
    29,
    "Elastic cartilage",
    "Rounded cells occupy lacunae in a matrix containing a network of dark elastic fibers.",
    "External ear",
    "Bends and returns to its original shape after the force is removed.",
  ],
  [
    30,
    "Fibrocartilage",
    "Rows of cells in lacunae lie between thick bands of collagen.",
    "Outer rings of intervertebral discs",
    "Withstands both compression and tension between vertebrae.",
  ],
  [
    31,
    "Compact bone",
    "Concentric rings of mineralized matrix surround a central canal. Small dark spaces lie between rings.",
    "Shaft of a long bone",
    "Provides rigid support and a lever for skeletal muscles.",
  ],
  [
    32,
    "Blood",
    "Numerous round cells have a lighter center. They circulate in a liquid matrix.",
    "Heart and blood vessels",
    "Carries oxygen inside red cells and dissolved nutrients in plasma.",
    6,
  ],
  [
    33,
    "Skeletal muscle",
    "Long parallel fibers have fine cross bands and several nuclei along the edge.",
    "Biceps brachii",
    "Shortens under voluntary control to help bend the elbow.",
    7,
  ],
  [
    34,
    "Cardiac muscle",
    "Striated fibers branch and join. Look for central nuclei and darker lines across some fibers.",
    "Heart wall",
    "Contracts rhythmically and involuntarily to pump blood.",
    8,
  ],
  [
    35,
    "Smooth muscle",
    "Tapered cells with long central nuclei form sheets without visible bands.",
    "Wall of the small intestine",
    "Propels intestinal contents through coordinated involuntary contractions.",
    9,
  ],
  [
    36,
    "Nervous tissue",
    "Large cell bodies extend thin branching processes among smaller cells.",
    "Brain, spinal cord and peripheral nerves",
    "Receives input and sends signals that can change the activity of muscles or other cells.",
    10,
  ],
].map(([id, name, shape, site, job, chapter]) => ({
  id,
  name,
  shape,
  site,
  job,
  chapter,
  group:
    id < 23
      ? "Epithelial"
      : id < 33
        ? "Connective"
        : id < 36
          ? "Muscle"
          : "Nervous",
}));
const problems = [
  [
    "The microvilli become shorter",
    "How would that change glucose absorption if the number of transporters per unit of membrane stayed the same?",
    1,
  ],
  [
    "Collagen bundles lose their alignment",
    "How would the tendon respond to a pull along its length?",
    5,
  ],
  [
    "Fewer gap junctions connect heart cells",
    "How might the timing of contraction change?",
    8,
  ],
  [
    "An axon loses some myelin",
    "What might happen to a message traveling toward the axon terminals?",
    10,
  ],
];
const questions = [
  [
    "Which change would most directly slow gas diffusion across an air sac?",
    [
      "Replacing the flat lining with several cell layers",
      "Increasing the surface area",
      "Shortening the path to a capillary",
    ],
    0,
    "A thicker barrier increases the distance a gas must travel.",
  ],
  [
    "What distinguishes pseudostratified epithelium from a truly stratified lining?",
    [
      "All the nuclei are at one level",
      "Every cell touches the basement membrane",
      "The surface is always flat",
    ],
    1,
    "Nuclei can occur at different levels even in one layer. In true stratification, only the basal layer touches the basement membrane.",
  ],
  [
    "Which junction helps limit leakage between intestinal epithelial cells?",
    ["Gap junction", "Desmosome", "Tight junction"],
    2,
    "Tight junctions regulate passage between neighboring cells. Desmosomes help cells resist separation.",
  ],
  [
    "Which feature best suits a tendon to its job?",
    ["Parallel collagen bundles", "A fluid matrix", "A brush border"],
    0,
    "Parallel fibers share the pull along the tendon as muscle transfers force to bone.",
  ],
  [
    "Why is blood classified as connective tissue?",
    [
      "It lines blood vessels",
      "Its cells are suspended in an extracellular matrix",
      "It contracts to move oxygen",
    ],
    1,
    "Plasma is the fluid matrix of blood. Red blood cells travel in it.",
  ],
  [
    "A slide shows cells in lacunae between thick collagen bundles. Which location fits?",
    ["Tracheal epithelium", "Heart wall", "Intervertebral disc"],
    2,
    "Fibrocartilage combines thick collagen bundles with cartilage cells in lacunae.",
  ],
  [
    "Both skeletal and cardiac muscle have striations. What points to cardiac muscle?",
    [
      "Branching cells joined by intercalated discs",
      "Many peripheral nuclei in one long fiber",
      "Spindle-shaped cells",
    ],
    0,
    "Intercalated discs connect cardiac muscle cells mechanically and electrically.",
  ],
  [
    "Which pair moves a meal along the small intestine?",
    [
      "Cartilage and bone",
      "Smooth muscle and local neurons",
      "Skeletal muscle and adipose tissue",
    ],
    1,
    "Local nerve circuits coordinate waves of smooth muscle contraction.",
  ],
  [
    "Which part of a typical neuron conveys impulses toward its terminals?",
    ["A dendrite", "The nucleus", "The axon"],
    2,
    "Most dendrites receive input. The axon carries impulses away from the cell body.",
  ],
  [
    "A gland sends a product through a duct to a surface. How is it classified?",
    ["Exocrine", "Endocrine", "Reticular"],
    0,
    "Exocrine glands release products onto surfaces, often through ducts. Endocrine glands release hormones into surrounding fluid for transport in blood.",
  ],
];
