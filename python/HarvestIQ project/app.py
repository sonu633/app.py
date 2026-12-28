from io import BytesIO

import pandas as pd
import streamlit as st
from data_loader import load_data


st.set_page_config(
    page_title="HarvestIQ | Market intelligence",
    page_icon="🌾",
    layout="wide",
)

st.title("HarvestIQ")
st.caption("Agricultural market intelligence | Prices, arrivals, and MSP")

price_columns = {
    "19 Dec": "Price on 19 Dec, 2026",
    "20 Dec": "Price on 20 Dec, 2026",
    "21 Dec": "Price on 21 Dec, 2026",
}
arrival_columns = {
    "19 Dec": "Arrival on 19 Dec, 2026",
    "20 Dec": "Arrival on 20 Dec, 2026",
    "21 Dec": "Arrival on 21 Dec, 2026",
}
msp_column = "MSP (Rs./Quintal) 2026-27"

with st.sidebar:
    st.header("Market data")
    uploaded_file = st.file_uploader(
        "Upload a market CSV",
        type=["csv"],
        help="Upload a file with the same commodity, price, arrival, and MSP columns.",
    )

if uploaded_file is not None:
    source_df = pd.read_csv(BytesIO(uploaded_file.getvalue()))
else:
    try:
        source_df = load_data()
    except FileNotFoundError:
        st.error("Market data CSV not found. Upload a compatible CSV in the sidebar.")
        st.stop()

required_columns = [
    "Commodity",
    "Commodity Group",
    msp_column,
    *price_columns.values(),
    *arrival_columns.values(),
]
missing_columns = [
    column for column in required_columns if column not in source_df.columns
]
if missing_columns:
    st.error(f"The uploaded dataset is missing required columns: {', '.join(missing_columns)}")
    st.stop()


def parse_numeric_column(values):
    return pd.to_numeric(
        values.astype("string").str.replace(",", "", regex=False),
        errors="coerce",
    )


def clear_commodity_filter():
    st.session_state["commodity_filter"] = []


def reset_dashboard_filters(groups):
    st.session_state["group_filter"] = list(groups)
    st.session_state["commodity_filter"] = []
    st.session_state["search_filter"] = ""
    st.session_state["market_day_filter"] = "21 Dec"
    st.session_state["show_msp_filter"] = True
    st.session_state["top_ten_filter"] = True
    st.session_state["selected_kpi"] = None


def render_chart_selection(event, chart_data, description):
    selected_rows = sorted(
        {
            index
            for selection in event.selection.selected
            for index in selection.get("data_indices", [])
        }
    )
    if selected_rows:
        st.caption("Selected chart records")
        st.dataframe(
            chart_data.iloc[selected_rows],
            hide_index=True,
            alt=description,
        )


numeric_columns = [
    msp_column,
    *price_columns.values(),
    *arrival_columns.values(),
]
with st.sidebar:
    st.subheader("Data cleaning")
    trim_whitespace = st.toggle(
        "Trim text whitespace",
        value=True,
        key="trim_text_filter",
    )
    remove_duplicates = st.toggle(
        "Remove exact duplicate rows",
        value=True,
        key="remove_duplicates_filter",
    )
    missing_strategy = st.selectbox(
        "Handle missing values",
        options=[
            "Keep missing values",
            "Drop rows with missing values",
            "Fill numeric gaps with column medians",
        ],
        key="missing_strategy_filter",
        help="Median filling affects numeric fields only; missing text fields remain empty.",
    )

cleaned_df = source_df.copy()
for column in numeric_columns:
    cleaned_df[column] = parse_numeric_column(cleaned_df[column])

if trim_whitespace:
    for column in ("Commodity", "Commodity Group"):
        cleaned_df[column] = cleaned_df[column].astype("string").str.strip()

duplicates_removed = 0
if remove_duplicates:
    duplicates_removed = int(cleaned_df.duplicated().sum())
    cleaned_df = cleaned_df.drop_duplicates().reset_index(drop=True)

rows_dropped_for_missing = 0
numeric_cells_filled = 0
if missing_strategy == "Drop rows with missing values":
    rows_dropped_for_missing = int(cleaned_df.isna().any(axis=1).sum())
    cleaned_df = cleaned_df.dropna().reset_index(drop=True)
elif missing_strategy == "Fill numeric gaps with column medians":
    for column in numeric_columns:
        median = cleaned_df[column].median()
        missing_count = int(cleaned_df[column].isna().sum())
        if pd.notna(median):
            cleaned_df[column] = cleaned_df[column].fillna(median)
            numeric_cells_filled += missing_count

df = cleaned_df

prices_by_day = {
    day: parse_numeric_column(df[column])
    for day, column in price_columns.items()
}
arrivals_by_day = {
    day: parse_numeric_column(df[column])
    for day, column in arrival_columns.items()
}
msps = parse_numeric_column(df[msp_column])
group_options = sorted(df["Commodity Group"].dropna().astype(str).unique().tolist())

with st.sidebar:
    st.subheader("Filters")
    selected_groups = st.multiselect(
        "Commodity groups",
        options=group_options,
        default=group_options,
        key="group_filter",
        on_change=clear_commodity_filter,
        help="Clear the selection to include every group.",
    )
    groups_for_options = selected_groups or group_options
    commodity_options = sorted(
        df.loc[df["Commodity Group"].isin(groups_for_options), "Commodity"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )
    selected_commodities = st.multiselect(
        "Commodities",
        options=commodity_options,
        default=[],
        key="commodity_filter",
        help="Leave empty to include all commodities in the selected groups.",
    )
    search_text = st.text_input(
        "Search commodity",
        key="search_filter",
        placeholder="For example, wheat",
    )
    selected_day = st.segmented_control(
        "Market date",
        options=list(price_columns),
        default="21 Dec",
        key="market_day_filter",
        required=True,
    )
    show_msp = st.toggle(
        "Compare prices with MSP",
        value=True,
        key="show_msp_filter",
    )
    top_ten = st.toggle(
        "Limit charts to top 10",
        value=True,
        key="top_ten_filter",
    )
    st.button(
        "Reset filters",
        icon=":material/restart_alt:",
        width="stretch",
        key="reset_filters_button",
        on_click=reset_dashboard_filters,
        args=(group_options,),
    )
    st.caption("Filters update the KPIs, charts, details, and exports.")

filter_mask = pd.Series(True, index=df.index)
if selected_groups:
    filter_mask &= df["Commodity Group"].isin(selected_groups)
if selected_commodities:
    filter_mask &= df["Commodity"].isin(selected_commodities)
if search_text.strip():
    filter_mask &= df["Commodity"].astype("string").str.contains(
        search_text.strip(),
        case=False,
        regex=False,
        na=False,
    )

filtered_df = df.loc[filter_mask].copy()
current_prices = prices_by_day[selected_day].reindex(filtered_df.index)
current_arrivals = arrivals_by_day[selected_day].reindex(filtered_df.index)
current_msps = msps.reindex(filtered_df.index)
price_label = f"Price on {selected_day} (Rs./quintal)"
arrival_label = f"Arrival on {selected_day}"
selected_day_label = f"{selected_day} 2026"

market_details = pd.DataFrame(
    {
        "Commodity": filtered_df["Commodity"],
        "Commodity Group": filtered_df["Commodity Group"],
        price_label: current_prices,
        arrival_label: current_arrivals,
        "MSP (Rs./quintal)": current_msps,
    }
)
price_msp = market_details.dropna(subset=[price_label, "MSP (Rs./quintal)"])
above_msp_count = int(
    (price_msp[price_label] > price_msp["MSP (Rs./quintal)"]).sum()
)
group_details = (
    filtered_df.groupby("Commodity Group")["Commodity"]
    .nunique()
    .reset_index(name="Commodity count")
)

chart_scope = hash(
    (
        selected_day,
        tuple(selected_groups),
        tuple(selected_commodities),
        search_text.casefold(),
        show_msp,
        top_ten,
    )
)

overview_tab, explore_tab, cleaning_tab, quality_tab, export_tab = st.tabs(
    ["Overview", "Explore data", "Data cleaning", "Data quality", "Export & about"]
)

with overview_tab:
    if filtered_df.empty:
        st.info("No commodities match these filters. Adjust the sidebar filters.")
    else:
        with st.card(
            "Market overview",
            icon=":material/insights:",
            caption=f"Filtered market indicators and trends for {selected_day_label}",
        ):
            st.caption(
                "Choose a KPI's **View details** button to inspect the records "
                "behind it. Missing numeric values are excluded from calculations."
            )

            kpi_detail_views = {
                "commodities": (
                    "Commodities",
                    market_details[["Commodity", "Commodity Group"]]
                    .drop_duplicates()
                    .sort_values(["Commodity Group", "Commodity"]),
                    "Commodity names and their groups",
                ),
                "groups": (
                    "Commodity groups",
                    group_details,
                    "Number of commodities in each group",
                ),
                "prices": (
                    "Price details",
                    market_details[["Commodity", price_label]]
                    .dropna(subset=[price_label])
                    .sort_values(price_label, ascending=False),
                    f"Reported commodity prices on {selected_day_label}",
                ),
                "arrivals": (
                    "Arrival details",
                    market_details[["Commodity", arrival_label]]
                    .dropna(subset=[arrival_label])
                    .sort_values(arrival_label, ascending=False),
                    f"Reported commodity arrivals on {selected_day_label}",
                ),
                "above_msp": (
                    "Commodities above MSP",
                    price_msp.loc[
                        price_msp[price_label] > price_msp["MSP (Rs./quintal)"],
                        ["Commodity", price_label, "MSP (Rs./quintal)"],
                    ].sort_values(price_label, ascending=False),
                    f"Commodities priced above MSP on {selected_day_label}",
                ),
            }

            kpi_cards = [
                (
                    "commodities",
                    ":blue[Commodities]",
                    f":blue[{filtered_df['Commodity'].nunique():,}]",
                    ":material/inventory_2:",
                    None,
                ),
                (
                    "groups",
                    ":violet[Commodity groups]",
                    f":violet[{filtered_df['Commodity Group'].nunique():,}]",
                    ":material/category:",
                    None,
                ),
                (
                    "prices",
                    ":orange[Average price (Rs./quintal)]",
                    f":orange[{current_prices.mean():,.2f}]"
                    if current_prices.notna().any()
                    else ":gray[No data]",
                    ":material/payments:",
                    None,
                ),
                (
                    "arrivals",
                    f":green[Total arrivals ({selected_day})]",
                    f":green[{current_arrivals.sum(min_count=1):,.2f}]"
                    if current_arrivals.notna().any()
                    else ":gray[No data]",
                    ":material/local_shipping:",
                    None,
                ),
                (
                    "above_msp",
                    ":red[Above MSP]",
                    f":red[{above_msp_count} / {len(price_msp)}]"
                    if not price_msp.empty
                    else ":gray[No data]",
                    ":material/price_check:",
                    "Commodities with both a reported price and an MSP.",
                ),
            ]
            selected_kpi = st.session_state.get("selected_kpi")
            with st.grid("auto", min_column_width=190, gap="small"):
                for key, label, value, icon, help_text in kpi_cards:
                    with st.container():
                        st.metric(
                            label,
                            value,
                            icon=icon,
                            help=help_text,
                            border=True,
                        )
                        button_label = (
                            "Hide details" if selected_kpi == key else "View details"
                        )
                        if st.button(
                            button_label,
                            key=f"show_{key}_details",
                            icon=":material/visibility:",
                            width="stretch",
                        ):
                            st.session_state["selected_kpi"] = (
                                None if selected_kpi == key else key
                            )

            st.subheader("Commodity comparison")
            st.caption(
                "Select a bar to inspect its data. Use the sidebar to filter "
                "the KPIs and charts."
            )
            chart_columns = st.columns(2)
            chart_limit = 10 if top_ten else len(filtered_df)

            price_chart_columns = ["Commodity", price_label]
            if show_msp:
                price_chart_columns.append("MSP (Rs./quintal)")
            price_chart_data = (
                market_details[price_chart_columns]
                .dropna(subset=[price_label])
                .nlargest(chart_limit, price_label)
                .sort_values(price_label)
                .reset_index(drop=True)
            )
            arrival_chart_data = (
                market_details[["Commodity", arrival_label]]
                .dropna(subset=[arrival_label])
                .nlargest(chart_limit, arrival_label)
                .sort_values(arrival_label)
                .reset_index(drop=True)
            )

            with chart_columns[0]:
                st.markdown(
                    f"**Market price{' vs. MSP' if show_msp else ''}** "
                    f"({selected_day})"
                )
                if price_chart_data.empty:
                    st.info("No reported prices for the current filters.")
                else:
                    price_series = [
                        {
                            "type": "bar",
                            "name": "Market price",
                            "selectedMode": "single",
                            "encode": {"x": price_label, "y": "Commodity"},
                        }
                    ]
                    if show_msp:
                        price_series.append(
                            {
                                "type": "bar",
                                "name": "MSP",
                                "selectedMode": "single",
                                "encode": {
                                    "x": "MSP (Rs./quintal)",
                                    "y": "Commodity",
                                },
                            }
                        )
                    price_event = st.echarts_chart(
                        {
                            "dataset": {"source": price_chart_data},
                            "legend": {},
                            "tooltip": {
                                "trigger": "axis",
                                "axisPointer": {"type": "shadow"},
                            },
                            "xAxis": {"type": "value", "name": "Rs./quintal"},
                            "yAxis": {"type": "category"},
                            "series": price_series,
                        },
                        height=max(340, 70 + 32 * len(price_chart_data)),
                        on_select="rerun",
                        key=f"price_comparison_{chart_scope}",
                        alt=f"Commodity market prices on {selected_day_label}"
                        + (" compared with MSP" if show_msp else ""),
                    )
                    render_chart_selection(
                        price_event,
                        price_chart_data,
                        "Selected commodity price comparison records",
                    )

            with chart_columns[1]:
                st.markdown(f"**Arrivals by commodity** ({selected_day})")
                if arrival_chart_data.empty:
                    st.info("No reported arrivals for the current filters.")
                else:
                    arrival_event = st.echarts_chart(
                        {
                            "dataset": {"source": arrival_chart_data},
                            "tooltip": {
                                "trigger": "axis",
                                "axisPointer": {"type": "shadow"},
                            },
                            "xAxis": {"type": "value", "name": "Reported arrival"},
                            "yAxis": {"type": "category"},
                            "series": [
                                {
                                    "type": "bar",
                                    "name": "Arrival",
                                    "selectedMode": "single",
                                    "encode": {
                                        "x": arrival_label,
                                        "y": "Commodity",
                                    },
                                }
                            ],
                        },
                        height=max(340, 70 + 32 * len(arrival_chart_data)),
                        on_select="rerun",
                        key=f"arrival_comparison_{chart_scope}",
                        alt=f"Commodity arrivals on {selected_day_label}",
                    )
                    render_chart_selection(
                        arrival_event,
                        arrival_chart_data,
                        "Selected commodity arrival records",
                    )

            with st.expander("Three-day market trends"):
                average_price_trend = pd.DataFrame(
                    {
                        "Date": list(price_columns.keys()),
                        "Average price (Rs./quintal)": [
                            prices_by_day[day].reindex(filtered_df.index).mean()
                            for day in price_columns
                        ],
                    }
                )
                total_arrival_trend = pd.DataFrame(
                    {
                        "Date": list(arrival_columns.keys()),
                        "Total arrivals": [
                            arrivals_by_day[day]
                            .reindex(filtered_df.index)
                            .sum(min_count=1)
                            for day in arrival_columns
                        ],
                    }
                )
                trend_columns = st.columns(2)
                with trend_columns[0]:
                    st.echarts_chart(
                        {
                            "dataset": {"source": average_price_trend},
                            "tooltip": {"trigger": "axis"},
                            "xAxis": {"type": "category"},
                            "yAxis": {"type": "value", "name": "Rs./quintal"},
                            "series": [
                                {
                                    "type": "line",
                                    "showSymbol": True,
                                    "encode": {
                                        "x": "Date",
                                        "y": "Average price (Rs./quintal)",
                                    },
                                }
                            ],
                        },
                        height=280,
                        alt="Average filtered commodity price from 19 to 21 Dec 2026",
                    )
                with trend_columns[1]:
                    st.echarts_chart(
                        {
                            "dataset": {"source": total_arrival_trend},
                            "tooltip": {"trigger": "axis"},
                            "xAxis": {"type": "category"},
                            "yAxis": {"type": "value", "name": "Total arrivals"},
                            "series": [
                                {
                                    "type": "line",
                                    "showSymbol": True,
                                    "encode": {
                                        "x": "Date",
                                        "y": "Total arrivals",
                                    },
                                }
                            ],
                        },
                        height=280,
                        alt="Total filtered arrivals from 19 to 21 Dec 2026",
                    )

            selected_kpi = st.session_state.get("selected_kpi")
            if selected_kpi in kpi_detail_views:
                detail_title, detail_data, detail_alt = kpi_detail_views[selected_kpi]
                st.subheader(detail_title)
                st.dataframe(detail_data, hide_index=True, alt=detail_alt)

with explore_tab:
    st.subheader("Explore filtered market data")
    st.caption(
        f"{len(filtered_df):,} records | {selected_day_label} metrics are added "
        "to the source columns."
    )
    explorer_data = filtered_df.copy()
    explorer_data[price_label] = current_prices
    explorer_data[arrival_label] = current_arrivals
    st.dataframe(
        explorer_data,
        hide_index=True,
        alt="Market records matching the selected sidebar filters",
    )

with cleaning_tab:
    st.subheader("Cleaning results")
    st.caption(
        "The dashboard and exports use this prepared dataset. Choose cleaning "
        "options in the sidebar to update the results."
    )
    if missing_strategy == "Drop rows with missing values":
        missing_action_label = "Rows dropped for missing values"
        missing_action_value = rows_dropped_for_missing
    elif missing_strategy == "Fill numeric gaps with column medians":
        missing_action_label = "Numeric cells median-filled"
        missing_action_value = numeric_cells_filled
    else:
        missing_action_label = "Missing cells retained"
        missing_action_value = int(df.isna().sum().sum())

    cleaning_metrics = st.columns(4)
    cleaning_metrics[0].metric("Source rows", f"{len(source_df):,}", border=True)
    cleaning_metrics[1].metric("Prepared rows", f"{len(df):,}", border=True)
    cleaning_metrics[2].metric(
        "Duplicate rows removed",
        f"{duplicates_removed:,}",
        border=True,
    )
    cleaning_metrics[3].metric(
        missing_action_label,
        f"{missing_action_value:,}",
        border=True,
    )

    cleaning_log = pd.DataFrame(
        [
            {
                "Cleaning step": "Numeric fields",
                "Result": f"Converted {len(numeric_columns)} price, arrival, and MSP columns to numbers",
            },
            {
                "Cleaning step": "Text whitespace",
                "Result": "Trimmed commodity and group names"
                if trim_whitespace
                else "Left text values unchanged",
            },
            {
                "Cleaning step": "Exact duplicates",
                "Result": f"Removed {duplicates_removed} duplicate rows"
                if remove_duplicates
                else "Kept duplicate rows",
            },
            {
                "Cleaning step": "Missing values",
                "Result": missing_strategy,
            },
        ]
    )
    st.dataframe(
        cleaning_log,
        hide_index=True,
        alt="Cleaning operations applied to the market dataset",
    )
    st.subheader("Prepared dataset preview")
    st.dataframe(
        df.head(20),
        hide_index=True,
        alt="First twenty rows of the prepared market dataset",
    )

with quality_tab:
    st.subheader("Data quality")
    quality_columns = st.columns(4)
    quality_columns[0].metric("Source rows", f"{len(source_df):,}", border=True)
    quality_columns[1].metric("Prepared rows", f"{len(df):,}", border=True)
    quality_columns[2].metric(
        "Duplicate rows",
        f"{int(df.duplicated().sum()):,}",
        border=True,
    )
    quality_columns[3].metric(
        "Missing cells",
        f"{int(df.isna().sum().sum()):,}",
        border=True,
    )
    quality_summary = pd.DataFrame(
        {
            "Data type": df.dtypes.astype(str),
            "Missing values": df.isna().sum(),
            "Unique values": df.nunique(),
        }
    ).rename_axis("Column").reset_index()
    st.dataframe(
        quality_summary,
        hide_index=True,
        alt="Missing and unique value counts for every dataset column",
    )
    with st.expander("Dataset summary"):
        st.write("Rows and columns:", df.shape)
        st.write("Commodity groups:", len(group_options))
        st.write("Filtered rows:", len(filtered_df))

with export_tab:
    st.subheader("Export filtered data")
    export_data = explorer_data.copy()
    excel_file = BytesIO()
    export_data.to_excel(excel_file, index=False, engine="openpyxl")
    st.download_button(
        "Download Excel",
        data=excel_file.getvalue(),
        file_name="harvestiq_market_data.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        icon=":material/download:",
    )
    st.download_button(
        "Download CSV",
        data=export_data.to_csv(index=False).encode("utf-8"),
        file_name="harvestiq_market_data.csv",
        mime="text/csv",
        icon=":material/download:",
    )
    with st.card(
        "About this project",
        icon=":material/info:",
        caption="Interactive agricultural market analytics",
    ):
        st.write(
            "Explore price and arrival changes, compare market prices with MSP, "
            "filter by commodity group or commodity, and export the filtered view. "
            "Built with Python, pandas, Streamlit, and Apache ECharts."
        )
git push origin main