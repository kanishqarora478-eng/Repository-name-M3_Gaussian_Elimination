"""
Structured narration script for all 6 scenes of the Gaussian Elimination video.
Each segment maps cleanly to an animation beat so audio and visuals stay locked in sync.
Target total duration: ~5 minutes (300-330s), strictly matching each scene's window.
"""

NARRATION_SEGMENTS = {
    "scene_1": [
        {
            "id": "s1_01",
            "text": (
                "Suppose we have three mystery lab components: "
                "a processor x, a memory module y, and a storage drive z."
            ),
        },
        {
            "id": "s1_02",
            "text": (
                "Three bundles give us three equations: x plus y plus z equals 6, "
                "2x plus 3y plus z equals 11, and x plus 2y plus 3z equals 14."
            ),
        },
        {
            "id": "s1_03",
            "text": (
                "So how can we find three unknown values "
                "when we have three interconnected equations?"
            ),
        },
        {
            "id": "s1_04",
            "text": (
                "Solving them individually with substitution gets messy fast, "
                "and for larger systems, guesswork breaks down."
            ),
        },
        {
            "id": "s1_05",
            "text": (
                "What we need is a clean, systematic algorithm: Gaussian Elimination."
            ),
        },
    ],
    "scene_2": [
        {
            "id": "s2_01",
            "text": (
                "Gaussian Elimination is a structured algorithm for solving linear systems step by step."
            ),
        },
        {
            "id": "s2_02",
            "text": (
                "First, we pack the coefficients of x, y, and z into a coefficient matrix, "
                "and append the constants behind a bar to form the augmented matrix."
            ),
        },
        {
            "id": "s2_03",
            "text": (
                "Each row is an equation. Our goal is Row Echelon Form, "
                "a staircase where every leading pivot has zeros below it."
            ),
        },
        {
            "id": "s2_04",
            "text": (
                "We use three elementary row operations: swapping two rows, "
                "scaling a row by a non-zero constant, and adding a multiple of one row to another."
            ),
        },
        {
            "id": "s2_05",
            "text": (
                "Because every move is reversible, the solution set never changes."
            ),
        },
    ],
    "scene_3": [
        {
            "id": "s3_01",
            "text": (
                "Visually, each linear equation in x, y, and z defines a flat plane in 3D space."
            ),
        },
        {
            "id": "s3_02",
            "text": (
                "Equation one, x plus y plus z equals 6, forms this cyan plane."
            ),
        },
        {
            "id": "s3_03",
            "text": (
                "Equation two, 2x plus 3y plus z equals 11, adds a blue plane. "
                "Together they intersect along this straight line."
            ),
        },
        {
            "id": "s3_04",
            "text": (
                "Now equation three, x plus 2y plus 3z equals 14, slices across that line "
                "at one unique common intersection point."
            ),
        },
        {
            "id": "s3_05",
            "text": (
                "That point is our unique solution. Let us encode these planes into an augmented matrix and solve it."
            ),
        },
    ],
    "scene_4": [
        {
            "id": "s4_01",
            "text": (
                "First, we write our system as the augmented matrix: "
                "1, 1, 1, 6; 2, 3, 1, 11; and 1, 2, 3, 14."
            ),
        },
        {
            "id": "s4_02",
            "text": (
                "Step one: our first pivot is 1 in row one, column one. "
                "We must eliminate the 2 and the 1 directly below it."
            ),
        },
        {
            "id": "s4_03",
            "text": (
                "Apply row two becomes row two minus 2 times row one. "
                "Subtracting 2, 2, 2, 12 from 2, 3, 1, 11 gives 0, 1, negative 1, and negative 1."
            ),
        },
        {
            "id": "s4_04",
            "text": (
                "Next, row three becomes row three minus row one. "
                "Subtracting 1, 1, 1, 6 from 1, 2, 3, 14 leaves 0, 1, 2, and 8. Column one is cleared!"
            ),
        },
        {
            "id": "s4_05",
            "text": (
                "Step two: move to the second pivot, 1 in row two, column two, "
                "and target the 1 directly beneath it."
            ),
        },
        {
            "id": "s4_06",
            "text": (
                "Apply row three becomes row three minus row two. "
                "Careful with signs: 2 minus negative 1 is 3, and 8 minus negative 1 is 9. "
                "Row three becomes 0, 0, 3, 9."
            ),
        },
        {
            "id": "s4_07",
            "text": (
                "Notice the pivot staircase, 1, 1, and 3, with zeros below. "
                "That is Row Echelon Form!"
            ),
        },
        {
            "id": "s4_08",
            "text": (
                "Step three is back substitution, starting from the bottom. "
                "Row three says 3z equals 9, so z equals 3."
            ),
        },
        {
            "id": "s4_09",
            "text": (
                "Row two says y minus z equals negative 1. "
                "Substituting z equals 3 gives y minus 3 equals negative 1, so y equals 2."
            ),
        },
        {
            "id": "s4_10",
            "text": (
                "Finally, row one says x plus y plus z equals 6. "
                "With y equals 2 and z equals 3, we get x equals 1. "
                "Our solution is x equals 1, y equals 2, z equals 3."
            ),
        },
    ],
    "scene_5": [
        {
            "id": "s5_01",
            "text": (
                "Let us verify x equals 1, y equals 2, and z equals 3 in the original equations."
            ),
        },
        {
            "id": "s5_02",
            "text": (
                "1 plus 2 plus 3 equals 6. "
                "2 times 1 plus 3 times 2 plus 3 equals 11. "
                "And 1 plus 2 times 2 plus 3 times 3 equals 14. All three hold!"
            ),
        },
        {
            "id": "s5_03",
            "text": (
                "In 3D space, 1, 2, 3 is the exact point where all three planes meet."
            ),
        },
        {
            "id": "s5_04",
            "text": (
                "Gaussian Elimination simply transformed the system into easier echelon planes "
                "without changing that intersection point."
            ),
        },
    ],
    "scene_6": [
        {
            "id": "s6_01",
            "text": (
                "Three key takeaways: first, convert any linear system into an augmented matrix."
            ),
        },
        {
            "id": "s6_02",
            "text": (
                "Second, elementary row operations reach Row Echelon Form while preserving solutions. "
                "Third, back substitution reveals every unknown."
            ),
        },
        {
            "id": "s6_03",
            "text": (
                "Thanks for watching, and good luck with Linear Algebra and Calculus!"
            ),
        },
    ],
}
