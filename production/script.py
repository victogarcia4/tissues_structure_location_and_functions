"""Each cue pairs the English narration with a short visual prompt."""

lessons = [
    (
        "Four tissue types",
        "Small intestine",
        None,
        [
            (
                "What happens to a bite of toast once it reaches your small intestine?",
                "From food to fuel",
            ),
            (
                "The lining absorbs nutrients, but what moves the food along? And what tells the muscle when to squeeze?",
                "One organ, several jobs",
            ),
            (
                "A tissue is a group of cells and the material around them working together. Here, four tissue types share the work.",
                "Epithelial, connective, muscle and nervous tissue",
            ),
        ],
    ),
    (
        "Simple columnar epithelium",
        "Small intestine",
        4,
        [
            (
                "Start at the opening inside the intestine, called the lumen. The surface facing that space is the apical surface.",
                "Apical surface facing the lumen",
            ),
            (
                "One layer of tall, tightly packed cells forms a simple columnar epithelium. The basal ends rest on a basement membrane.",
                "One layer of tall cells",
            ),
            (
                "Look at the tiny projections along the top. These microvilli increase the surface area available for absorption.",
                "Microvilli increase surface area",
            ),
            (
                "As sugars enter the cells, tight junctions help control what can slip between neighboring cells.",
                "Selective absorption",
            ),
        ],
    ),
    (
        "Simple squamous epithelium",
        "Air sacs of the lungs",
        0,
        [
            (
                "Now imagine oxygen taking that same route across a sheet of tall cells. Could a thinner sheet speed up diffusion?",
                "How far must oxygen travel?",
            ),
            (
                "In the lungs, flat cells cover most of the surface of each air sac. One thin layer is called simple squamous epithelium.",
                "A single layer of flat cells",
            ),
            (
                "Watch the oxygen cross. A short diffusion distance helps oxygen reach nearby blood quickly.",
                "Rapid gas exchange",
            ),
        ],
    ),
    (
        "Stratified squamous epithelium",
        "Esophagus",
        8,
        [
            (
                "Think back to swallowing that toast. Rough edges can scrape the lining of your esophagus.",
                "Friction during swallowing",
            ),
            (
                "Here, several layers of cells protect the tissue below. We name the shape by looking at the surface cells.",
                "Several layers resist abrasion",
            ),
            (
                "The top cells are flat. Even as some wear away, others remain underneath. This is stratified squamous epithelium.",
                "Flat cells at the surface",
            ),
        ],
    ),
    (
        "Areolar connective tissue",
        "Beneath the epithelium",
        12,
        [
            (
                "Look beneath an epithelial sheet. In loose connective tissue, the spaces between cells are part of the story.",
                "Cells separated by matrix",
            ),
            (
                "Fibroblasts produce fibers, including collagen. The fibers and surrounding ground substance form the extracellular matrix.",
                "Fibers and ground substance",
            ),
            (
                "In the intestine, this loose mesh supports the lining. Nutrients can diffuse through the ground substance toward capillaries.",
                "Support and diffusion",
            ),
        ],
    ),
    (
        "Dense regular connective tissue",
        "Tendon",
        18,
        [
            (
                "What if we packed the collagen into parallel bundles? Now we have the pattern of dense regular connective tissue.",
                "Parallel collagen bundles",
            ),
            (
                "Look for the thin, dark nuclei of fibroblasts between the wavy bundles. Watch the waves straighten under tension.",
                "Fibroblasts between bundles",
            ),
            (
                "In a tendon, the bundles resist pulling along their length. They transmit force from muscle to bone.",
                "Force along one axis",
            ),
        ],
    ),
    (
        "Blood",
        "Inside blood vessels",
        29,
        [
            (
                "Blood is also a connective tissue. Where is its matrix?",
                "Where is the matrix?",
            ),
            (
                "The fluid around the cells is plasma. Dissolved nutrients, including glucose from your toast, travel in it.",
                "Plasma carries dissolved nutrients",
            ),
            (
                "The red blood cells carry oxygen. Their flexible, biconcave shape helps them squeeze through narrow capillaries.",
                "Red blood cells carry oxygen",
            ),
        ],
    ),
    (
        "Skeletal muscle",
        "Muscles that move bones",
        31,
        [
            (
                "You used skeletal muscle to lift the toast. Notice the long, parallel fibers with several nuclei near the edge of each fiber.",
                "Many nuclei near the surface",
            ),
            (
                "The repeating bands are striations. They reflect the orderly arrangement of contractile proteins inside the fiber.",
                "Repeating bands",
            ),
            (
                "Watch the bands move closer together as the fibers shorten. Skeletal muscle gives you voluntary control of that movement.",
                "Voluntary movement",
            ),
        ],
    ),
    (
        "Cardiac muscle",
        "Heart wall",
        33,
        [
            (
                "The heart pumps blood without a conscious command. Its muscle also has striations, so look for a second clue.",
                "Involuntary contraction",
            ),
            (
                "Cardiac muscle cells branch, and most have a single central nucleus. Dark lines called intercalated discs mark where cells meet.",
                "Branches and central nuclei",
            ),
            (
                "At these discs, strong attachments hold the cells together. Gap junctions let electrical signals spread, helping the cells contract together.",
                "Intercalated discs coordinate a beat",
            ),
        ],
    ),
    (
        "Smooth muscle",
        "Intestinal wall",
        36,
        [
            (
                "Back in the intestine, look at the muscle cells in the wall. Each tapers at both ends around a single central nucleus.",
                "Spindle-shaped cells",
            ),
            (
                "These cells have contractile proteins, but no visible striations. We call this smooth muscle.",
                "No visible striations",
            ),
            (
                "Watch one group shorten, then the next. Coordinated waves of involuntary contraction help propel food along the intestine.",
                "Waves of contraction",
            ),
        ],
    ),
    (
        "Nervous tissue",
        "Brain, spinal cord and nerves",
        38,
        [
            (
                "How does a muscle get a message? Nervous tissue contains neurons that carry signals, and glial cells that support them.",
                "Neurons and glia",
            ),
            (
                "Follow the branches on the left. Dendrites receive input, and the cell body integrates incoming signals.",
                "Dendrites receive input",
            ),
            (
                "An electrical impulse can travel along the axon toward its terminals. Some glial cells wrap axons in myelin, which speeds conduction.",
                "An impulse travels along the axon",
            ),
            (
                "At a terminal, a neuron can release a chemical messenger that changes the activity of another cell.",
                "Communication at a synapse",
            ),
        ],
    ),
    (
        "One organ, four tissues",
        "Small intestine",
        None,
        [
            (
                "Now put the pieces together. As food stretches the intestinal wall, local circuits of neurons help coordinate smooth muscle contractions.",
                "Nervous tissue coordinates movement",
            ),
            (
                "Smooth muscle moves the contents along. The epithelial lining absorbs sugars, and connective tissue supports the lining and its blood vessels.",
                "Movement, absorption and support",
            ),
            (
                "When you study a slide, start with the pattern. How are the cells arranged? What lies between them? What job does that structure make possible?",
                "Structure, location and function",
            ),
        ],
    ),
]
scenes = [(name, loc, [s for s, _ in pairs]) for name, loc, photo, pairs in lessons]
experiments = [
    "With fewer microvilli, the cells have less membrane available for transport. Even if the lining stays intact, it can absorb less glucose in the same amount of time.",
    "Parallel collagen bundles resist tension along a tendon. If the bundles become disorganized, fewer fibers share a pull in that direction.",
    "Gap junctions allow electric current to pass between cardiac muscle cells. With fewer working channels, a signal can spread more slowly and the contraction may be less coordinated.",
    "Myelin insulates segments of an axon. Loss of myelin can slow or interrupt the impulse before it reaches the terminals.",
]
