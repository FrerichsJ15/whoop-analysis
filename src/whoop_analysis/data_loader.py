import pandas as pd
from pathlib import Path

def load_data(dropna: bool = True) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load WHOOP from CSV filess
    
    Args:
        dropna: If True, remove rows with any missing values from all DataFrames. Defaults to True (recommended).
    
    Returns:
        Tuple of DataFrames in order: (journals, phys, sleeps, workouts).
    """

    data_path = Path(__file__).parents[2] / 'data' / '2025-11-28'

    # load data
    journals = pd.read_csv(Path(data_path, 'journal_entries.csv'), parse_dates=['Cycle start time', 'Cycle end time'])
    phys = pd.read_csv(Path(data_path, 'physiological_cycles.csv'), parse_dates=['Cycle start time', 'Cycle end time', 'Sleep onset', 'Wake onset'])
    sleeps = pd.read_csv(Path(data_path, 'sleeps.csv'), parse_dates=['Cycle start time', 'Cycle end time', 'Sleep onset', 'Wake onset'])
    workouts = pd.read_csv(Path(data_path, 'workouts.csv'), parse_dates=['Cycle start time', 'Cycle end time', 'Workout start time', 'Workout end time'])
    
    if dropna:
        journals = journals.dropna()
        phys = phys.dropna()
        sleeps = sleeps.dropna()
        workouts = workouts.dropna()

    # category transformations
    workouts['Activity name'] = workouts['Activity name'].astype('category')
    
    return journals, phys, sleeps, workouts

if __name__ == '__main__':
    journals, phys, sleeps, workouts = load_data(dropna=True)
