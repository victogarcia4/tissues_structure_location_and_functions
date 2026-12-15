"""Stable LP1 ordering for both the film and the study guide."""

from pathlib import Path

source = Path(__file__).resolve().parents[1] / "05 Tissue"
photos = [
    source / name
    for name in [
        "LP1-S17-Simple_squamous_epithelium_alveolar_walls.jpg",
        "LP1-S17-Simple_squamous_epithelium_lung_alveoli.jpg",
        "LP1-S18-Simple_cuboidal_epithelium_kidney_tubules.jpg",
        "LP1-S18-Simple_cuboidal_epithelium_tubule_closeup.jpg",
        "LP1-S19-Simple_columnar_epithelium.jpg",
        "LP1-S19-Simple_columnar_epithelium_intestinal_villi.jpg",
        "LP1-S20-Pseudostratified_ciliated_columnar_epithelium.jpg",
        "LP1-S20-Pseudostratified_columnar_epithelium_trichrome.jpg",
        "LP1-S21-Stratified_squamous_epithelium_esophagus.jpg",
        "LP1-S22-Transitional_epithelium_ureter.jpg",
        "LP1-S23-Connective_tissue_classification_chart.jpg",
        "LP1-S24-Areolar_connective_tissue_fibers_and_cells.jpg",
        "LP1-S24-Areolar_connective_tissue_spread.jpg",
        "LP1-S25-Adipose_tissue_adipocytes.jpg",
        "LP1-S25-Adipose_tissue_low_power.jpg",
        "LP1-S26-Reticular_connective_tissue_silver_stain.jpg",
        "LP1-S26-Reticular_tissue_lymphatic_organ.jpg",
        "LP1-S27-Dense_regular_connective_tissue.jpg",
        "LP1-S27-Dense_regular_connective_tissue_fibroblast_nuclei.jpg",
        "LP1-S28-Hyaline_cartilage_chondrocytes_in_lacunae.jpg",
        "LP1-S28-Hyaline_cartilage_with_perichondrium.jpg",
        "LP1-S29-Elastic_cartilage.jpg",
        "LP1-S29-Elastic_cartilage_elastin_stain_labelled.jpg",
        "LP1-S29-Elastic_cartilage_labelled.jpg",
        "LP1-S30-Fibrocartilage.jpg",
        "LP1-S30-Fibrocartilage_chondrocyte.jpg",
        "LP1-S30-Fibrocartilage_collagen_bundles.jpg",
        "LP1-S31-Compact_bone_ground_section.jpg",
        "LP1-S31-Compact_bone_osteon.jpg",
        "LP1-S32-Blood_smear.jpg",
        "LP1-S33-Skeletal_muscle_fibers_striations.jpg",
        "LP1-S33-Skeletal_muscle_tissue.jpg",
        "LP1-S34-Cardiac_muscle_tissue.jpg",
        "LP1-S34-Cardiac_muscle_tissue_branching_fibers.png",
        "LP1-S35-Smooth_muscle_cells_spindle_nuclei.jpg",
        "LP1-S35-Smooth_muscle_teased_labelled.jpg",
        "LP1-S35-Smooth_muscle_tissue.jpg",
        "LP1-S36-Nervous_tissue_neuron_and_neuroglia_labelled.jpg",
        "LP1-S36-Nervous_tissue_neurons_smear.jpg",
    ]
]
