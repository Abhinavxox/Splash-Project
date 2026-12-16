// Ready-made examples so people can try Lectern with one click.
// Questions for the example lecture come from the P1 test set
// (prototypes/P1-explain-and-ask/test-set.json); the last one per slide is
// deliberately NOT on the slide, to show that Lectern says so instead of guessing.

export const EXAMPLE_LECTURE = 'lecture2'
export const EXAMPLE_SLIDE = 23

const BY_PAGE: Record<number, string[]> = {
  22: [
    'How many labelled training images are shown, and what are their labels?',
    'How does the nearest neighbour classifier decide the label of the query?',
    'In what year was this dataset published?',
  ],
  23: [
    'What is the L1 distance between the two images in the example?',
    'How is each cell of the third grid computed?',
    'Which programming language was used to compute this distance?',
  ],
  52: [
    'What equation defines the linear classifier?',
    'What are the dimensions of W?',
    'What test accuracy does this classifier reach on CIFAR-10?',
  ],
}

const GENERIC = [
  'What is this slide about, in one sentence?',
  'What are the main parts of the picture?',
  'Explain the formula in words.',
]

export function exampleQuestions(lecture: string, page: number): string[] {
  return (lecture === EXAMPLE_LECTURE && BY_PAGE[page]) || GENERIC
}
