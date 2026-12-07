"""Writes slides.tex (beamer, plain style) for a tour of DESI public data.
Edit the tables below and run: python3 make_slides.py && tectonic slides.tex"""

DOC = "https://data.desi.lbl.gov/doc/releases/{rel}/vac/{slug}/"

# (doc slug, title as on the DESI doc page, one-line description, data path)
DR1 = [
 ("lsdr9-photometry", "Legacy Surveys DR9 Photometric Catalogs for DESI Targets",
  "Legacy Surveys DR9 (Tractor) photometry for observed and potential DESI targets.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/lsdr9-photometry/iron/v1.1"),
 ("skyspec", "Sky Spectra DR1 Catalog", "Exemplar sky spectra with their metadata.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/skyspec"),
 ("bao-cosmo-params", "DESI DR1 BAO cosmology results",
  "Cosmology chains and posterior maximization for the DR1 BAO results.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/bao-cosmo-params"),
 ("full-shape-cosmo-params", "DESI DR1 Full Shape cosmology results",
  "Cosmology chains and posterior maximization for the DR1 full-shape results.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/full-shape-cosmo-params"),
 ("full-shape-bao-clustering", "DESI DR1 Full Shape and BAO clustering products",
  "Power spectra, correlation functions, window and covariance matrices for DR1 full shape and BAO.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/full-shape-bao-clustering"),
 ("mws", "DR1 Stellar Catalogue (Milky Way Survey)",
  "Radial velocities, abundances and atmospheric parameters for stellar spectra.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/mws/iron/v1.0/"),
 ("mws-bhb", "MWS Catalog of Blue Horizontal Branch Stars",
  "Spectroscopically confirmed blue horizontal branch stars.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/mws-bhb/v1.0/"),
 ("mws-specdis", "MWS SpecDis Catalog",
  "Spectrophotometric distances for about 4 million stars, from a neural network.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/mws-specdis"),
 ("mws-spdist", "MWS SPDist Catalog",
  "Spectrophotometric distances for all MWS stars, from a multilayer perceptron.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/mws-spdist"),
 ("stellar-reddening", "Stellar Reddening VAC",
  "Stars and spectra used to measure dust reddening.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/stellar-reddening/"),
 ("bgs-groups", "DESI DR1 BGS Galaxy Group Catalog",
  "Galaxy groups in the Bright Galaxy Survey from the Self-Calibrated Group Finder.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/bgs-groups"),
 ("hetdex", "DESI HETDEX Follow-up Catalog",
  "HETDEX and DESI spectra of Lyman-alpha emitter candidates.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/hetdex"),
 ("desivast", "DESIVAST Catalog",
  "Cosmic voids in the DR1 BGS volume, three void finders (Rincon et al. 2025, ApJ 982, 38).",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/desivast"),
 ("extragalactic-dwarfs", "The DESI Extragalactic Dwarf Galaxy Catalog",
  "Extragalactic dwarf galaxies observed in DR1.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/extragalactic-dwarfs"),
 ("emfit", "EmFit", "Emission-line fits for galaxies at z < 0.45.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/emfit"),
 ("fastspecfit", "FastSpecFit Spectral Synthesis and Emission-Line Catalog",
  "Stellar continuum and emission-line fits to DESI spectra with FastSpecFit.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/fastspecfit"),
 ("fastphot", "FastPhot Spectral Synthesis Catalog",
  "FastSpecFit fits to the broadband photometry only.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/fastphot"),
 ("gfinder", "Gfinder Halo-based Group Catalog",
  "Halo-based groups from Legacy Surveys DR9 galaxies with z-band < 21.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/gfinder/"),
 ("stellar-mass-emline", "Stellar Mass and Emission Line Catalog",
  "Stellar masses (CIGALE SED fits) and emission-line measurements for DR1 galaxies.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/stellar-mass-emline/"),
 ("strong-lensing", "DESI Strong Lensing Catalog",
  "Spectroscopic observations of strong lenses.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/strong-lensing"),
 ("agngal", "AGN/Galaxy Classification Catalog",
  "AGN and quasar identification for galaxies of all target classes.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/agngal"),
 ("cigale", "AGN Host Galaxies Physical Properties VAC",
  "Stellar masses and physical properties from SED fits with AGN templates.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/cigale/"),
 ("qmassiron", "BHMass Catalog",
  "Iron-corrected black hole masses from Mg II for quasars at 0.6 < z < 1.6.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/qmassiron"),
 ("dla-cnn-gp", "Damped Lyman-alpha Catalog (CNN and GP finders)",
  "DLA parameters from the neural-network and Gaussian-process finders.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/dla-cnn-gp/"),
 ("dla-toolkit", "Damped Lyman-alpha Catalog from the DLA Toolkit",
  "DLA parameters from the template-based DLA Toolkit.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/dla-toolkit"),
 ("civ-absorber", "CIV Absorber Catalog from DESI DR1 Quasars",
  "C IV absorption systems in DESI quasar spectra.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/civ-absorber"),
 ("mgii-absorber", "Mg II Absorber Catalog",
  "Mg II absorption systems in DESI quasar spectra.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/mgii-absorber/v1.0/"),
 ("zlya", "Lya Working Group Quasar Redshift Catalog (zlya)",
  "Updated quasar redshifts and BAL information used in the DR1 Lyman-alpha BAO analysis.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/zlya"),
 ("lya-deltas", "Lyman-alpha Year 1 Deltas Catalog",
  "Lyman-alpha forest flux-transmission field (deltas) for the DR1 BAO analysis.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/lya-deltas/"),
 ("lya-correlations", "Lyman-alpha Year 1 Correlations Catalog",
  "Correlation functions, distortion matrices and covariances for the DR1 Lyman-alpha BAO analysis.",
  "https://data.desi.lbl.gov/public/dr1/vac/dr1/lya-correlations"),
]

EDR = [
 ("zcat", "DESI Redshift Value-added Catalogs",
  "Redshift summary tables: zpix (healpix coadds, 2.45 M rows) and ztile (tile coadds, 3.21 M rows).",
  "https://data.desi.lbl.gov/public/edr/vac/edr/zcat/fuji/v1.0/"),
 ("lss", "Large-scale Structure (LSS) Catalogs",
  "Clustering catalogs and randoms for BGS, LRG, ELG and QSO.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/lss/v2.0/"),
 ("lsdr9-photometry", "Legacy Surveys DR9 Photometric Catalogs for DESI Targets",
  "Legacy Surveys DR9 photometry for EDR targets.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/lsdr9-photometry/fuji/v2.1"),
 ("fastspecfit", "FastSpecFit Spectral Synthesis and Emission-Line Catalog",
  "Stellar continuum and emission-line fits to EDR spectra (Fuji).",
  "https://data.desi.lbl.gov/public/edr/vac/edr/fastspecfit"),
 ("stellar-mass-emline", "Stellar Mass and Emission Line Catalog",
  "Stellar masses and emission-line measurements for EDR galaxies.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/stellar-mass-emline/"),
 ("provabgs", "PROVABGS Catalog",
  "Probabilistic galaxy properties from SED fits for the Bright Galaxy Survey.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/provabgs/v1.0/"),
 ("cigale", "AGN Host Galaxies Physical Properties VAC",
  "Physical properties of AGN host galaxies from CIGALE fits.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/cigale/"),
 ("qso", "Quasar (QSO) Redshift Catalog", "Quasar redshift catalog for the EDR.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/qso/"),
 ("balqso", "Broad Absorption Line (BAL) Quasar Catalog", "Quasars with broad absorption lines.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/bal/fuji/v1.0/"),
 ("dlaqso", "Damped Lyman-alpha (DLA) Quasar Catalog", "Damped Lyman-alpha absorbers in quasar spectra.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/dla/"),
 ("lymanalpha", "Lyman-alpha Catalog", "Lyman-alpha forest products for EDR quasars.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/lya/fuji/v0.3/"),
 ("mgii-absorber", "Mg II Absorber Catalog", "Mg II absorption systems in quasar spectra.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/mgii-absorber/v1.0/"),
 ("mws", "Milky Way Survey Catalog of Stellar Parameters", "Stellar parameters for MWS stars in the EDR.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/mws/fuji/v1.0/"),
 ("uchuu", "UCHUU-DESI Catalog", "Mock galaxy catalog built on the Uchuu simulation.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/uchuu/"),
 ("vi", "Visual Inspection Catalogs", "Visual inspection of spectra used to validate redshifts.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/vi/v1.0/"),
 ("epoviz", "Visualization and Outreach Catalog", "A catalog and notebook for visualization and outreach.",
  "https://data.desi.lbl.gov/public/edr/vac/edr/epoviz/"),
]


def esc(s):
    return s.replace("&", r"\&").replace("%", r"\%").replace("_", r"\_").replace("#", r"\#")


def vac_frames(rel, vacs, per=4):
    """Up to `per` catalogs per slide, one bullet per catalog."""
    n = -(-len(vacs) // per)  # number of slides; sizes balanced, never above `per`
    bounds = [round(i * len(vacs) / n) for i in range(n + 1)]
    chunks = [vacs[bounds[i]:bounds[i + 1]] for i in range(n)]
    frames = []
    for k, chunk in enumerate(chunks, 1):
        items = "".join(
            rf"""\item \textbf{{{esc(title)}}}: {esc(what)}\\
Docs: \url{{{DOC.format(rel=rel, slug=slug)}}}\\
Data: \url{{{data}}}
"""
            for slug, title, what, data in chunk)
        frames.append(rf"""
\begin{{frame}}{{{rel.upper()} value-added catalogs ({k}/{len(chunks)})}}
\footnotesize
\begin{{itemize}}\setlength{{\itemsep}}{{0.8em}}
{items}\end{{itemize}}
\end{{frame}}
""")
    return "".join(frames)


HEAD = r"""\documentclass[aspectratio=169,11pt]{beamer}
\usepackage[T1]{fontenc}
\usepackage{xurl}
\usepackage{hyperref}
\usepackage{listings}
\setbeamertemplate{navigation symbols}{}
\setbeamertemplate{footline}[frame number]
\setbeamercolor{frametitle}{fg=black}
\setbeamercolor{title}{fg=black}
\setbeamertemplate{itemize items}{-}
\hypersetup{colorlinks=true, urlcolor=blue!60!black}
\urlstyle{same}
\lstset{basicstyle=\ttfamily\footnotesize, columns=fullflexible, keepspaces=true}

\title{DESI Public Data: EDR and DR1}
\subtitle{Tutorials, value-added catalogs and cosmic-web catalogs}
\author{Jaime E. Forero-Romero\\ Universidad de los Andes}
\date{DESI Winter Collaboration Meeting, Mexico City hub, December 2026}

\begin{document}

\begin{frame}
\titlepage
\vspace{-1.5em}
\begin{center}
\includegraphics[height=0.2\textheight]{figs/qr_repo.png}\\
\footnotesize Slides: \url{https://github.com/forero/desi-public-data-slides}
\end{center}
\end{frame}

\begin{frame}{Two public releases}
{\small
\begin{tabular}{lll}
 & EDR & DR1 \\ \hline
Data taken & Dec 2020 to Jun 2021 & May 2021 to Jun 2022 \\
Content & Survey Validation & Main Survey (plus SV reprocessed) \\
Unique targets & 1.8 million & more than 18 million \\
Production & Fuji & Iron \\
Root URL & \url{https://data.desi.lbl.gov/public/edr} & \url{https://data.desi.lbl.gov/public/dr1} \\
\end{tabular}}
\vspace{1em}
\begin{itemize}
\item Both under CC BY 4.0.
\item Docs: \url{https://data.desi.lbl.gov/doc/releases/}
\end{itemize}
\end{frame}


\begin{frame}{DR1 footprint}
\centering
\includegraphics[width=\textwidth]{figs/footprint_dr1.png}\\
\small Main-survey tiles in DR1 (May 2021 to June 2022). Each circle is one 3.2-degree DESI pointing.\\
From \texttt{tiles-iron.csv}; script in \texttt{scripts/plot\_footprints.py}.
\end{frame}

\begin{frame}{EDR footprint: the rosettes}
\centering
\includegraphics[width=\textwidth]{figs/footprint_edr.png}\\
\small The One-Percent Survey (SV3) observed 20 rosettes many times: complete, deep samples over about 175 deg$^2$.\\
From \texttt{tiles-fuji.csv}.
\end{frame}


\begin{frame}{EDR rosettes and overlapping fields}
\centering\scriptsize\renewcommand{\arraystretch}{0.85}
\begin{tabular}{rrrl}
Rosette & RA [deg] & Dec [deg] & Field \\ \hline
R0 & 150.10 & 2.18 & \textbf{COSMOS}, DES/LSST deep, CFHTLS-D2, HSC UD, VVDS-F10 \\
R1 & 179.60 & 0.00 & \textbf{GAMA} G12, KiDS-N \\
R2 & 183.10 & 0.00 & \textbf{GAMA} G12, KiDS-N \\
R3 & 189.90 & 61.80 & GOODS-North \\
R4 & 194.75 & 28.20 & Coma cluster \\
R5 & 210.00 & 5.00 & VVDS-F14 \\
R6 & 215.50 & 52.50 & DEEP2, CFHTLS-D3/W3 \\
R7 & 217.80 & 34.40 & Bo\"otes NDWFS/AGES \\
R8 & 216.30 & -0.60 & \textbf{GAMA} G15, HSC DR2, KiDS-N \\
R9 & 219.80 & -0.60 & \textbf{GAMA} G15, HSC DR2, KiDS-N \\
R10 & 218.05 & 2.43 & \textbf{GAMA} G15, HSC DR2, KiDS-N \\
R11 & 242.75 & 54.98 & ELAIS-N1, HSC deep \\
R12 & 241.05 & 43.45 & HSC DR2 \\
R13 & 245.88 & 43.45 & HSC DR2 \\
R14 & 252.50 & 34.50 & XDEEP2 \\
R15 & 269.73 & 66.02 & Ecliptic pole, Euclid deep \\
R16 & 194.75 & 24.70 & Coma outskirts \\
R17 & 212.80 & -0.60 & \textbf{GAMA} G15, HSC DR2, KiDS-N \\
R18 & 269.73 & 62.52 & Near ecliptic pole \\
R19 & 236.10 & 43.45 & HSC DR2 \\
\end{tabular}

\vspace{0.4em}
Rosette number = ASTRA-DESI \texttt{ZONE}. From Zapata-Zuluaga et al. 2026 (arXiv:2604.01456), Table 1.
\end{frame}

\begin{frame}{Ways to get the data}
\begin{itemize}
\item Direct download (HTTPS): \url{https://data.desi.lbl.gov/public/}
\item European mirror (PIC): \url{https://webdav-hdfs.pic.es/data/public/DESI/DR1}
\item At NERSC: \texttt{/global/cfs/cdirs/desi/public/}
\item Astro Data Lab, databases \texttt{desi\_edr} and \texttt{desi\_dr1}, TAP at \url{https://datalab.noirlab.edu/tap}
\item SPARCL, coadded spectra: \texttt{pip install sparclclient}
\end{itemize}
\vspace{0.5em}
Data Lab and SPARCL need no NERSC account.
\end{frame}

\begin{frame}{The tutorials repository}
\url{https://github.com/desihub/tutorials}
\vspace{0.5em}
\begin{itemize}
\item \texttt{01\_getting\_started/}: Setup, QuickStart, CoreConcepts, DataOrganization, RedshiftCatalogs, Spectra, PublicDatabaseAccess
\item \texttt{01\_getting\_started/EDR/}: EDR notebooks, also on Google Colab
\item \texttt{02\_digging\_deeper/}: Redrock outputs, resolution matrix
\item \texttt{database/}: SPARCL at NERSC, spectroscopic production database
\end{itemize}
\vspace{0.5em}
Start with \texttt{00\_Setup.md}, then \texttt{01\_QuickStart.ipynb}.
\end{frame}

\begin{frame}{Core concepts}
\begin{itemize}
\item SURVEY (cmx, sv1, sv2, sv3, main, special) and PROGRAM (dark, bright, backup, other)
\item Tiles and healpix: spectra are coadded per tile or per healpix
\item Petals, spectrographs, cameras (b, r, z) and fibers
\item Productions are named after mountains: Fuji (EDR), Iron (DR1)
\end{itemize}
\vspace{0.5em}
From \texttt{01\_getting\_started/02\_CoreConcepts.md}.
\end{frame}

\begin{frame}[fragile]{First step: the redshift catalog}
DR1 summary catalogs: \url{https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/zcatalog/v1/}
\vspace{0.5em}
\begin{lstlisting}
from astropy.table import Table
url = ("https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/"
       "zcatalog/v1/zpix-main-bright.fits")
z = Table.read(url, hdu=1)
good = (z["ZWARN"] == 0) & z["ZCAT_PRIMARY"]
print(len(z), good.sum())
\end{lstlisting}
\vspace{0.5em}
\texttt{zall-pix-iron.fits} has everything in one file. These files are large: download once.
\end{frame}

\begin{frame}{Value-added catalogs (VACs)}
\begin{itemize}
\item Catalogs built by DESI working groups on top of the redshifts and spectra
\item DR1 has 30 VACs, EDR has 16
\item @SELECTION@
\item Each one has a documentation page and a data directory
\item List: \url{https://data.desi.lbl.gov/doc/vac/}
\end{itemize}
\vspace{0.5em}
Next slides: up to four VACs per slide, DR1 first, then EDR.
Last: the ASTRA-DESI cosmic-web catalogs, which are non-official VACs.
\end{frame}
"""

COSMIC = r"""

\section{FastSpecFit and FastPhot}

\begin{frame}[t]{FastSpecFit and FastPhot: inputs and outputs}
\footnotesize
\begin{columns}[t]
\column{0.5\textwidth}
\textbf{FastSpecFit} (\texttt{fastspec})
\begin{itemize}
\item Fits jointly the DESI b, r, z spectrum and the $g, r, z$ + WISE W1 to W4 photometry
\item Redshift fixed: Redrock, or QuasarNet for QSO targets
\item Stellar population templates (Chabrier IMF) with dust ($\tau_V$) and velocity dispersion
\item Emission lines: 46 lines, Ly$\alpha$ to [S\,III], with broad Balmer components and tied narrow-line widths
\item Outputs: \texttt{LOGMSTAR}, \texttt{SFR}, \texttt{AGE}, \texttt{ZZSUN}, \texttt{TAUV}, \texttt{VDISP}, \texttt{DN4000}; line fluxes, EWs, widths and shifts; rest-frame magnitudes and K-corrections; aperture corrections
\item HDUs: \texttt{METADATA}, \texttt{SPECPHOT}, \texttt{FASTSPEC}, \texttt{MODELS} (best-fit continuum and line spectra)
\end{itemize}
\column{0.48\textwidth}
\textbf{FastPhot} (\texttt{fastphot})
\begin{itemize}
\item Fits only the photometry: $g, r, z$ + WISE W1 to W4
\item Same templates, fixed at the DESI redshift
\item Outputs: the same stellar and rest-frame quantities (\texttt{LOGMSTAR}, \texttt{SFR}, \texttt{DN4000\_MODEL}, absolute magnitudes, K-corrections)
\item No emission lines, no model spectra: only \texttt{METADATA} and \texttt{SPECPHOT}
\end{itemize}
\vspace{0.5em}
About 18 M objects in DR1, one row per spectrum.\\[0.5em]
Docs: \url{https://fastspecfit.readthedocs.io}\\
Cite Moustakas et al. 2023 (ascl:2308.005) and Moustakas et al. 2026 (arXiv:2611.22914)
\end{columns}
\end{frame}

\section{AGN catalogs}

\begin{frame}{AGN catalogs in DESI: overview}
\footnotesize
\begin{tabular}{llll}
VAC & Release & Method & Objects \\ \hline
AGN/Galaxy Classification & DR1 & emission-line and WISE diagnostics & 17,995,599 \\
AGN Host Galaxies (CIGALE) & DR1 & SED fitting with an AGN component & 17,149,172 \\
AGN Host Galaxies (CIGALE) & EDR & same as DR1 & 1,286,124 \\
BHMass & DR1 & single-epoch Mg II black hole masses & 490,468 \\
\end{tabular}
\vspace{1em}
\begin{itemize}
\item The classification and CIGALE catalogs cover all galaxies and quasars; AGN are flagged, not pre-selected
\item EDR is about 13 times smaller than DR1
\item All of them join with the redshift catalogs on \texttt{TARGETID}
\end{itemize}
\end{frame}

\begin{frame}[t]{AGN/Galaxy Classification (DR1, \texttt{agngal})}
\small
\begin{itemize}
\item All DR1 extragalactic spectra with $z>0.001$, from every target class (BGS, LRG, ELG, QSO, MWS, secondary)
\item Optical and UV diagnostics: [N\,II], [S\,II], [O\,I] and He\,II BPT, WHAN, BLUE, MEx, KEx, [Ne\,V]
\item Infrared: WISE colour cuts (Jarrett 2011, Stern 2012, Mateos 2012, Assef 2018, Yao 2020, Hviding 2022)
\item Broad lines flagged at FWHM $\geq$ 1200 km/s (H$\alpha$, H$\beta$, Mg\,II, C\,IV)
\item Line fluxes from FastSpecFit; no SED fitting
\item Key columns: \texttt{OPT\_UV\_TYPE}, \texttt{IR\_TYPE}, \texttt{AGN\_MASKBITS}; second HDU with fluxes, widths and \texttt{LOGMSTAR}
\item File \texttt{agngal\_desi.fits}, tutorial in \texttt{v1.0/tutorial/}
\item Cite Juneau et al. (in preparation)
\end{itemize}
\end{frame}

\begin{frame}[t]{AGN Host Galaxies Physical Properties (CIGALE, DR1 and EDR)}
\small
\begin{itemize}
\item Every good galaxy and QSO spectrum, any target class: about 17 M in DR1, 1.3 M in EDR
\item CIGALE SED fits to $g, r, z$ and WISE W1 to W4, with the Fritz et al. (2006) AGN model
\item Delayed SFH, Bruzual \& Charlot (2003), Chabrier IMF, Calzetti attenuation, Dale (2014) dust
\item Key columns: \texttt{LOGM}, \texttt{LOGSFR}, \texttt{AGNFRAC}, \texttt{AGNLUM}, \texttt{AGNPSY} (viewing angle, type 1 or 2), quality flags
\item Files: \texttt{IronPhysProp\_v1.2.fits} (DR1), \texttt{FujiPhysProp\_v1.4.fits} (EDR), plus Afterburner-redshift versions
\item Cite Siudek et al. 2024, A\&A 691, A308
\end{itemize}
\end{frame}

\begin{frame}[t]{BHMass (DR1, \texttt{qmassiron})}
\small
\begin{itemize}
\item 490,468 main-survey quasars with $0.6<z<1.6$ and $r<22$
\item Mg\,II line fitted with DASpec; FastSpecFit values also included
\item Single-epoch black hole masses with five calibrations: Vestergaard \& Osmer 2009, Shen et al. 2011, Le et al. 2020, Yu et al. 2023, Pan et al. 2025 (iron-corrected)
\item Key columns: \texttt{FWHM\_DAS}, \texttt{L3000\_DAS}, \texttt{LOGMASS\_DAS\_Pan25}
\item File \texttt{VAC\_BHmass\_338\_v1.7.fits}
\item Cite Pan et al. (in preparation)
\end{itemize}
\end{frame}

\begin{frame}{Cosmic-web catalogs: ASTRA-DESI (non-official VACs)}
\begin{itemize}
\item ASTRA classifies every galaxy as void, sheet, filament or knot, with probabilities from 100 random realizations
\item Code: \url{https://github.com/forero/ASTRA-DESI}
\item Method paper: RASTI 4, rzaf032 (2025)
\item Non-official VACs: not part of the DESI data releases, distributed by the authors
\item Built only from public EDR and DR1 data
\item Two public data releases on Zenodo, CC BY 4.0
\end{itemize}
\end{frame}

\begin{frame}{ASTRA-DESI EDR (non-official VAC)}
\begin{itemize}
\item Zenodo: \url{https://zenodo.org/records/22694998} (v0.14, September 2026)
\item The 20 EDR rosettes (zones 00 to 19)
\item BGS 241,746; LRG 112,649; ELG 267,345; QSO 35,566 objects
\item Folders: \texttt{raw/}, \texttt{classification/}, \texttt{probabilities/}
\item About 5 GB in total: \texttt{raw} 4.0 GB, \texttt{classification} 968 MB, \texttt{probabilities} 5.9 MB
\item Paper: Zapata-Zuluaga et al. 2026, arXiv:2604.01456
\end{itemize}
\end{frame}

\begin{frame}{ASTRA-DESI DR1 (non-official VAC)}
\begin{itemize}
\item Zenodo: \url{https://zenodo.org/records/22003899} (v0.14, August 2026)
\item NGC and SGC
\item BGS ANY 5.52 M; BGS BRIGHT 3.96 M; LRG 2.14 M; ELG 2.43 M; QSO 1.22 M objects
\item Folders: \texttt{raw/}, \texttt{classification/}, \texttt{probabilities/}, \texttt{properties/}, \texttt{void\_catalogs/}
\item \texttt{properties/} carries stellar mass and SFR from the DR1 stellar-mass-emline VAC
\item About 67 GB in total: \texttt{raw} 43.3 GB, \texttt{classification} 23.5 GB, \texttt{properties} 289 MB, \texttt{probabilities} 141 MB, \texttt{void\_catalogs} 13 MB
\end{itemize}
\end{frame}

\begin{frame}[fragile]{Reading an ASTRA-DESI file}
\begin{lstlisting}
# after: tar xzf probabilities.tar.gz
from astropy.table import Table
p = Table.read("probabilities/zone_00_probability.fits.gz", hdu=1)
print(p.colnames)
print(p.meta["RELEASE"], p.meta["ZONE"])
\end{lstlisting}
\vspace{0.5em}
Every file is a gzipped FITS table, data in HDU 1. Join with DESI catalogs on \texttt{TARGETID}.
\end{frame}


\section{Example: EDR environment}

\begin{frame}{Example: the cosmic web in the EDR}
Zapata-Zuluaga, Guevara-Montoya, Torres-Gomez, Hernandez \& Forero-Romero 2026,\\
\emph{The Cosmic Web in the DESI Early Data Release: A Probabilistic Environment Catalog}, arXiv:2604.01456
\vspace{0.5em}
\begin{itemize}
\item Built from public EDR data only
\item Every BGS, LRG, ELG and QSO in the 20 rosettes gets a web-type probability
\item Next slides: figures from the paper
\end{itemize}
\end{frame}

\begin{frame}{EDR VACs used in the paper}
\begin{columns}
\column{0.52\textwidth}
\small
\begin{itemize}
\item LSS catalogs v2.0: data and randoms, masks and weights\\
BGS $0.01<z<0.6$, LRG $0.4<z<1.1$,\\ ELG $0.6<z<1.6$, QSO $0.6<z<3.5$
\item Stellar Mass and Emission Line Catalog v1.0: \texttt{SED\_MASS}, \texttt{SED\_SFR} (CIGALE), \texttt{FLUX\_G}, \texttt{FLUX\_R}, matched on \texttt{TARGETID}
\end{itemize}
\column{0.46\textwidth}
\includegraphics[width=\textwidth]{figs/data_redshift_object.png}
\end{columns}
\end{frame}

\begin{frame}{Light cone: all EDR rosettes}
\centering
\includegraphics[height=0.78\textheight]{figs/classification_redshift_polar.png}\\
\small RA versus redshift, colour is the ASTRA $r$ parameter ($-1$ underdense, $+1$ overdense).
\end{frame}

\begin{frame}{Light cones: one rosette, four tracers}
\centering
\includegraphics[height=0.78\textheight]{figs/classification_wedge_zone_00.png}\\
\small Rosette 0, most probable web type for each object.
\end{frame}

\begin{frame}{Light cone: BGS in comoving coordinates}
\centering
\includegraphics[height=0.78\textheight]{figs/classification_wedge_zone_00_BGS.png}\\
\small Rosette 0, BGS, comoving distance in Mpc, split in four slices.
\end{frame}

\begin{frame}{Web-type fractions versus redshift}
\centering
\includegraphics[height=0.8\textheight]{figs/count_fraction_count_fraction.png}\\
\small Data (left) and randoms (right), per tracer.
\end{frame}

\begin{frame}{Stellar mass by environment}
\centering
\includegraphics[height=0.8\textheight]{figs/mass_mass_dist.png}\\
\small Stellar masses from the Stellar Mass and Emission Line VAC.
\end{frame}

\begin{frame}{BGS colour and star formation by environment}
\centering
\includegraphics[width=\textwidth]{figs/mass_pdf.png}\\
\vspace{0.5em}
\small $g-r$, SFR and sSFR distributions per web type.
\end{frame}

\begin{frame}{sSFR versus stellar mass}
\centering
\includegraphics[height=0.8\textheight]{figs/mass_ssfr_compare.png}\\
\small BGS at $z<0.1$ and $z>0.1$, compared with SDSS and a semi-analytic model.
\end{frame}

\begin{frame}{Clustering by web type}
\centering
\includegraphics[height=0.78\textheight]{figs/lrg_combined_tpcf_cross_inner1p5.png}\\
\small LRG cross-correlation with each web type: monopole and quadrupole, 20 rosettes.
\end{frame}

\begin{frame}{Getting help and giving credit}
\begin{itemize}
\item Help forum: \url{https://help.desi.lbl.gov}
\item Tutorial bugs: \url{https://github.com/desihub/tutorials/issues}
\item Acknowledgments (required): \url{https://data.desi.lbl.gov/doc/acknowledgments/}
\item Cite the release paper and the paper of each VAC you use
\end{itemize}
\vspace{1em}
\begin{center}
\includegraphics[height=0.25\textheight]{figs/qr_repo.png}\\
\small These slides: \url{https://github.com/forero/desi-public-data-slides}
\end{center}
\end{frame}

\end{document}
"""

# Only the VACs closest to galaxy and quasar physics are shown.
KEEP_DR1 = ["bgs-groups", "gfinder", "desivast", "extragalactic-dwarfs", "hetdex", "fastspecfit",
            "fastphot", "emfit", "stellar-mass-emline", "agngal", "cigale",
            "qmassiron", "zlya", "dla-cnn-gp", "dla-toolkit", "civ-absorber", "mgii-absorber"]
KEEP_EDR = ["fastspecfit", "stellar-mass-emline", "provabgs", "cigale", "qso", "balqso",
            "dlaqso", "mgii-absorber"]
NDR1, NEDR = len(DR1), len(EDR)
DR1 = sorted([v for v in DR1 if v[0] in KEEP_DR1], key=lambda v: KEEP_DR1.index(v[0]))
EDR = sorted([v for v in EDR if v[0] in KEEP_EDR], key=lambda v: KEEP_EDR.index(v[0]))
assert len(DR1) == len(KEEP_DR1) and len(EDR) == len(KEEP_EDR)
HEAD = HEAD.replace("@SELECTION@", f"Shown here: the {len(DR1)} DR1 and {len(EDR)} EDR VACs closest to galaxy and quasar physics")

out = [HEAD]
out.append("\n\\section{DR1 VACs}\n")
out.append(vac_frames("dr1", DR1))
out.append("\n\\section{EDR VACs}\n")
out.append(vac_frames("edr", EDR))
out.append(COSMIC)
open("slides.tex", "w").write("".join(out))
print(len(DR1), len(EDR))
