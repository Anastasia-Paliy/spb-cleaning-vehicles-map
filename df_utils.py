from collections import Counter, defaultdict
import pandas as pd
import matplotlib.pyplot as plt

def get_nan_table(df):
    return (
        df.isna()
          .sum()
          .to_frame(name="nan_count")
          .assign(
              nan_percent=lambda x: x["nan_count"] / len(df) * 100,
              notna_count=lambda x: len(df) - x["nan_count"],
              notna_percent=lambda x: 100 - x["nan_percent"],
              pd_type=lambda x: x.index.map(df.dtypes),
              element_type=lambda x: x.index.map(
                  lambda col: ", ".join(
                      sorted(
                          df[col]
                          .dropna()
                          .map(lambda v: type(v).__name__)
                          .unique()
                      )
                  )
              )
          )
          .reset_index()
          .rename(columns={"index": "column"})
    )


def get_zero_table(df):
    return (df
            .eq(0)
            .sum()
            .to_frame(name="zero_count")
            .assign(
                zero_percent=lambda x: x["zero_count"] / len(df) * 100,
                type=lambda x: x.index.map(df.dtypes))
            .query("zero_count > 0")
            .reset_index()
            .rename(columns={"index": "column"})
    )


def get_value_counts_table(s, dropna=False):
    vc = s.value_counts(dropna=dropna).rename("count").reset_index(name="count")
    vc = vc.rename(columns={s.name: "value"})
    vc["percent"] = vc["count"] / len(s) * 100
    return vc



def get_grouped_value_counts(df, group_cols, value_col):
    return pd.DataFrame(
        df.groupby(group_cols)[value_col]
        .value_counts(normalize=True)
        .rename("percent")
        .mul(100)
    )


def plot_value_counts_bar(
    s,
    *,
    dropna=True,
    title=None,
    xlabel=None,
    ylabel="Count",
    rotation=0,
    figsize=(10, 4),
):
    vc = s.value_counts(dropna=dropna).sort_index()

    plt.figure(figsize=figsize)
    plt.bar(vc.index, vc.values, width=0.8)

    plt.title(title or s.name)
    plt.xlabel(xlabel or s.name)
    plt.ylabel(ylabel)
    plt.xticks(vc.index, rotation=rotation)

    plt.tight_layout()
    plt.show()


def get_json_nan_table(s):
    null_count = Counter()
    total_count = Counter()
    types = defaultdict(set)

    for d in s.dropna():
        for k, v in d.items():
            total_count[k] += 1

            if v is None:
                null_count[k] += 1
            else:
                types[k].add(type(v).__name__)

    null_table = pd.DataFrame({
        "type": pd.Series({
            k: ", ".join(sorted(v))
            for k, v in types.items()
        }),
        "null_count": pd.Series(null_count),
        "total_count": pd.Series(total_count),
    }).fillna({"null_count": 0, "total_count": 0})

    null_table[["null_count", "total_count"]] = (
        null_table[["null_count", "total_count"]].astype(int)
    )

    null_table["null_percent"] = (
        null_table["null_count"] / null_table["total_count"] * 100
    )

    return null_table
    
    
def get_list_of_json_nan_table(s):
    null_count = Counter()
    total_count = Counter()
    types = defaultdict(set)

    for lst in s.dropna():
        for d in lst:
            for k, v in d.items():
                total_count[k] += 1
    
                if v is None:
                    null_count[k] += 1
                else:
                    types[k].add(type(v).__name__)

    null_table = pd.DataFrame({
        "type": pd.Series({
            k: ", ".join(sorted(v))
            for k, v in types.items()
        }),
        "null_count": pd.Series(null_count),
        "total_count": pd.Series(total_count),
    }).fillna({"null_count": 0, "total_count": 0})

    null_table[["null_count", "total_count"]] = (
        null_table[["null_count", "total_count"]].astype(int)
    )

    null_table["null_percent"] = (
        null_table["null_count"] / null_table["total_count"] * 100
    )

    return null_table
    
    
def get_list_of_json_value_counts_table(s, key, dropna=False):
    values = [
        d.get(key)
        for lst in s.dropna()
        for d in lst
    ]
    return get_value_counts_table(pd.Series(values), dropna=dropna)
    
    
def get_json_value_counts_table(s, key, dropna=False):
    values = [
        d.get(key)
        for d in s.dropna()
    ]
    return get_value_counts_table(pd.Series(values), dropna=dropna)
    
    
def get_column_types_table(s):
    return (
        s.map(lambda x: type(x).__name__)
         .value_counts()
         .rename_axis("type")
         .to_frame("count")
         .assign(percent=lambda x: x["count"] / len(s) * 100)
    )