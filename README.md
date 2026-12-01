# Collar Voltage Workflow

![Collar voltage chart: a newly fitted collar charging each day inside its normal band (Sample EarthRanger data)](resources/thumbnail.png)

*A healthy, newly fitted collar: its voltage rises each afternoon as the solar panel charges and
falls overnight, staying inside the shaded band. Made from the Sample EarthRanger, not real data.*

## Introduction

This workflow helps you to spot GPS collars whose batteries are failing before they stop
reporting. It turns each collar's battery (source) voltage readings into a chart that compares
the time range with an earlier comparison period.

**What this workflow does:**
- Downloads the subject group's observations, with their observation details, from **EarthRanger**
  for your time range and for a comparison period just before it
- Reads each fix's battery voltage from the observation details
  (the first of `battery`, `mainVoltage`, `batt` or `power` that the collar reports)
- Charts each subject's voltage over the time range against the comparison period's normal band
  (2.5–97.5%) and mean
- Shows the charts on a dashboard and collects them into a Word report

A full guide, technical notes and troubleshooting are in [`docs/`](docs/index.html).

## Prerequisites

Before using this workflow, you need:

1. **Ecoscope Desktop** installed on your computer
   - If you haven't installed it yet, please follow the installation instructions for Ecoscope Desktop

2. **EarthRanger Data Source** configured in Ecoscope
   - You must have already set up a connection to your EarthRanger server
   - Your data source should be configured with proper authentication credentials
   - You'll need to know the name of your configured data source (e.g., "Sample EarthRanger")

3. **Collared subjects that report their voltage** in EarthRanger
   - A subject group containing them (Admin → Observations → Subject groups)
   - Observations whose details include the voltage as `battery`, `mainVoltage`, `batt` or `power`.
     Open a recent observation of one subject in EarthRanger to check the name its collar uses.

## Installation

These steps are for Ecoscope Desktop.

1. Select "Workflow Templates" tab
2. Click "+ Add Template"
3. Copy and paste this URL https://github.com/wildlife-dynamics/wt-source-voltage and wait for the workflow template to be downloaded and initialized
4. The template will now appear in your available template list

## Configuration Guide

### Basic Configuration

#### 1. Workflow Details
- **Workflow Name** (required): the title shown on the dashboard.
- **Workflow Description**: shown under the title.

#### 2. Connect to EarthRanger
- **Data Source** (required): the EarthRanger connection to read from.

#### 3. Time Range
- **Since** / **Until** (required): the period to chart.
- **Timezone**: the time zone for these dates and for the times on the charts.

#### 4. Subject Group
- **Subject Group Name**: the collared subjects to chart, picked from the chosen data source's
  subject groups. Each subject gets its own chart. Default: `Elephants`.

#### 5. Previous Period
- **Comparison Period** (required): how far back the comparison period starts. It always ends
  where your time range starts. Its readings set each chart's normal band.
  - **Preset**: 1, 3 or 6 months back, 1 year back, or the same length as your time range.
    Default: 1 month back.
  - **Custom**: years, months, weeks and days to go back.
  - **Calendar**: an exact start date.

  A longer comparison period gives a steadier band. A subject with no readings in it (a newly
  fitted collar) is charted against its own readings instead.

#### 6. Cover Page Logo
- **Logo** (optional): an image for the Word report's cover page, downloaded from a URL or taken
  from a file on this computer. Leave it empty for a cover page without a logo.

### Advanced Configuration

None. The voltage field names, the chart style and the report template are fixed in the workflow.

## Running the Workflow

Once you've configured all the settings:

1. **Review your configuration**
   - Double-check your time range, data source, and subject group

2. **Save and run**
   - Click the "Submit" and the workflow will show up in "My Workflows" table button in Ecoscope Desktop
   - Click on "Run" and the workflow will begin processing

3. **Monitor progress and wait for completion**
   - You'll see status updates as the workflow runs
   - Processing time depends on:
     - The size of your date range and comparison period
     - The number of subjects in the group (one chart and one report page each)
   - The workflow completes with status "Success" or "Failed"

A month for three collars takes about half a minute.

## Understanding Your Results

### Data Outputs

#### Relocations (`relocations.parquet`, `previous_period_relocations.parquet`)
GeoParquet files of the cleaned fixes for the time range and for the comparison period, with the
subject's name, sex and subtype, the fix time and the observation details the voltage is read from.

#### Collar Voltage Report (`overall_report.docx`)
A Word report with a cover page (the period, who prepared it, when, and the logo if you gave one)
and one chart per subject, in alphabetical order. It is also on the dashboard as a download.

#### Charts (`<subject>_historic_voltage.html` and `.png`)
Each subject's chart as an interactive page and as an image.

### Visual Outputs (Dashboard)

#### Collar Voltage
One chart per subject; pick the subject at the top of the dashboard.
- **Current Voltage** (dark blue line): the collar's readings over your time range.
- **Historic 2.5% - 97.5%** (shaded band): the range of the subject's readings in the comparison
  period, leaving out the lowest and highest 2.5%.
- **Historic Mean** (red dotted line): the comparison period's average.

A healthy solar collar rises each afternoon and falls each night, inside the band. A line that
drifts below the band, or whose daily rise flattens out, points to a failing battery or solar
panel. Plan a collar check or replacement before it stops reporting.

### How the Results Are Calculated

#### Normal voltage band
For each subject, the 2.5th and 97.5th percentiles and the mean of its voltage readings in the
comparison period. If the subject has no readings there, its readings in the time range are used.
A band of a single value (a constant voltage) is widened by 2.5% each way so it stays visible.

## Common Use Cases & Examples

### Example 1: Monthly collar health check
- **Time Range**: last month (e.g. 1–30 November 2024)
- **Subject Group**: the collared group, e.g. `Rhinos`
- **Comparison Period**: Preset → 3 months back
- **Result**: on the Sample EarthRanger, Najin's line slides out of her band through November
  while Kifaru and Faru stay inside theirs. That's a collar to check.

## Troubleshooting

### Common Issues and Solutions

#### No charts, or a subject without a chart
- **Cause**: the collar doesn't report a voltage under `battery`, `mainVoltage`, `batt` or `power`, or the subject had no fixes in the time range.
- **Solution**: open one of the subject's recent observations in EarthRanger and check the name
  of its voltage field. Subjects without a voltage reading are left out.

#### A chart with a very wide band
- **Cause**: the comparison period includes readings from before a collar change or a battery
  replacement.
- **Solution**: choose a shorter comparison period, or a Calendar start after the change.

#### The run fails while downloading the report template
- **Cause**: the Word template is downloaded at run time, and the download failed (no internet,
  or the link is blocked).
- **Solution**: check this computer's internet connection and run again.

More in [docs/troubleshooting.html](docs/troubleshooting.html).
