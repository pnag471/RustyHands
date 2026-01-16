from music21 import converter

def extract_notes_from_file(file_path: str):
    """Extract note names (A-G with octave) from a MusicXML or MIDI file."""
    score = converter.parse(file_path)
    notes = [n.nameWithOctave for n in score.recurse().notes]
    return notes
