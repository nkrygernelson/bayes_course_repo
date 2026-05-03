"""
Compile weekly reading PDFs from Murphy1 (book1.pdf), Murphy2 (book2.pdf), and Bishop.
Page ranges are determined from PDF outlines (section-based), not raw page numbers.
All page numbers below are 1-indexed PDF page numbers.
"""
import pypdf
import os

BASE = '/Users/nicholaskryger/MMC/Baje_reading/'
M1 = BASE + 'book1.pdf'
M2 = BASE + 'book2.pdf'
B  = BASE + 'Bishop-Pattern-Recognition-and-Machine-Learning-2006.pdf'

# Each entry: (pdf_path, start_page, end_page) — 1-indexed, inclusive
# Determined by finding section starts in PDF outlines.
weeks = {
    2: [
        # Murphy1: 2.2.3 Sets of related RVs + 2.2.4 Independence (before 2.2.5 at p70)
        (M1, 68, 69),
        # Murphy1: 2.4 Bernoulli & Binomial + binary logistic regression (before 2.5 at p83)
        (M1, 79, 82),
        # Murphy1: 2.6 Univariate Gaussian through 2.6.2 PDF (before 2.6.3 at p89)
        (M1, 87, 88),
        # Murphy1: 2.6.5 Dirac delta (before 2.6.6 at p91)
        (M1, 90, 90),
        # Murphy1: 4.6.7 Bayesian ML + 4.6.8 Computational issues (before 4.7 at p184)
        (M1, 177, 183),
    ],
    3: [
        # Murphy1: 3.1 Joint distributions (before 3.2 at p110)
        (M1, 107, 109),
        # Murphy1: 3.2 Multivariate Gaussian through 3.2.3 Marginals/conditionals (before 3.2.4 at p115)
        (M1, 110, 114),
        # Murphy1: 3.3 Linear Gaussian systems (before 3.4 at p123)
        (M1, 116, 122),
        # Murphy1: Ch11 intro + 11.2 Least squares through 11.2.2 (before 11.2.3 at p406)
        (M1, 401, 405),
        # Murphy1: 11.2.3 Other approaches to MLE (incl. 11.2.3.6 noise variance) (before 11.2.4 at p410)
        (M1, 406, 409),
        # Murphy1: 11.3 Ridge regression + 11.3.1 MAP estimate (before 11.3.2 at p413)
        (M1, 411, 412),
        # Murphy1: 11.7 Bayesian linear regression (before 11.8 at p441)
        (M1, 435, 440),
        # Bishop: 3.4 Bayesian Model Comparison + 3.5 Evidence Approximation (before 3.6 at p192)
        (B,  181, 191),
    ],
    4: [
        # Murphy1: 3.6 Probabilistic graphical models (before 3.7 at p133)
        (M1, 129, 132),
        # Murphy1: 4.6.6 Credible intervals (before 4.6.7 at p177)
        (M1, 176, 176),
        # Murphy1: 4.7.4 Confidence intervals + 4.7.5 CI vs credible intervals (before 4.7.6 at p189)
        (M1, 187, 188),
        # Murphy1: 10.1 Intro + 10.2 Binary logistic regression through 10.2.4 SGD (before 10.2.5 at p376)
        (M1, 369, 375),
        # Murphy1: 10.5 Bayesian logistic regression + Laplace approx (before 10.6 at p397)
        (M1, 393, 396),
    ],
    5: [
        # Murphy1: 3.2.3 Marginals and conditionals of MVN (before 3.2.4 at p115)
        (M1, 114, 114),
        # Murphy1: 4.6.5 Empirical priors (incl. 4.6.5.3) (before 4.6.6 at p176)
        (M1, 174, 175),
        # Murphy1: Ch17 Kernel Methods intro + 17.1 Mercer kernels (before 17.2 at p604)
        (M1, 597, 603),
        # Murphy1: 17.2 Gaussian processes through 17.2.6 Estimating the kernel (before 17.2.7 at p611)
        (M1, 604, 610),
        # Murphy2: 18.2.1 Stationary kernels (incl. 18.2.1.1-18.2.1.3) (before 18.2.2 at p723)
        (M2, 718, 722),
    ],
    6: [
        # Murphy2: 18.4 GPs with non-Gaussian likelihoods through 18.4.2 Multiclass (before 18.4.3 at p737)
        (M2, 735, 736),
        # Murphy1: 13.1 Intro + 13.2 MLPs through 13.2.4 Example models (before 13.2.5 at p464)
        (M1, 455, 463),
    ],
    7: [
        # Murphy1: 2.7 Common univariate distributions (before 2.8 at p96)
        (M1, 91, 95),
        # Murphy1: Ch12 Generalized Linear Models (all; before Ch13 at p455)
        (M1, 445, 454),
        # Murphy2: 18.4 GPs with non-Gaussian likelihoods (full section, before 18.5 at p738)
        (M2, 735, 737),
        # Murphy1: 5.1 Bayesian decision theory through 5.1.5 Regression problems (before 5.1.6 at p207)
        (M1, 197, 206),
        # Murphy2: 14.2 Evaluating predictive models + calibration (before 14.3 at p619)
        (M2, 612, 618),
        # Murphy1: 6.1 Entropy (before 6.2 at p243)
        (M1, 237, 242),
    ],
    8: [
        # Murphy2: Ch11 Monte Carlo methods through 11.5.3 Choosing the proposal (before 11.6 at p528)
        (M2, 517, 527),
        # Murphy2: Ch12 MCMC intro + 12.1 + 12.2 through 12.2.3 Proposal dists (before 12.2.4 at p539)
        (M2, 533, 538),
    ],
    9: [
        # Murphy2: 2.6.4 Stationary distribution of a Markov chain (before 2.7 at p89)
        (M2, 85, 88),
        # Murphy2: 12.2 Metropolis-Hastings (before 12.3 at p539)
        (M2, 534, 538),
        # Murphy2: 12.5 Hamiltonian Monte Carlo (before 12.6 at p558)
        (M2, 551, 557),
        # Murphy2: 12.6 MCMC convergence (before 12.7 at p567)
        (M2, 558, 566),
    ],
    10: [
        # Murphy2: 2.2.2 Continuous distributions on R (Student's t in 2.2.2.3) (before 2.2.3 at p47)
        (M2, 44, 46),
        # Murphy2: 2.2.5 Multivariate dists (Wishart 2.2.5.5 + Dirichlet 2.2.5.7) (before 2.3 at p56)
        (M2, 51, 55),
        # Murphy2: Ch28 + 28.2.1 Gaussian Mixture Models (before 28.2.2 at p966)
        (M2, 963, 965),
        # Murphy2: 2.7 Divergence measures / KL-divergence (before Ch3 at p97)
        (M2, 89, 96),
        # Murphy2: Ch10 Variational inference + 10.1 through 10.1.3 (before 10.1.4 at p478)
        (M2, 473, 477),
        # Murphy2: 10.3 CAVI through 10.3.6 (VBEM for GMM) (before 10.3.7 at p504)
        (M2, 489, 503),
        # Bishop (optional/alternative): Dirichlet p.76-77 → PDF p96-97
        (B,   96,  97),
        # Bishop: Gaussian-Wishart p.97-102 + Student's t p.102-105 → PDF p117-125
        (B,  117, 125),
        # Bishop: Mixtures of Gaussians p.110-113 → PDF p130-133
        (B,  130, 133),
        # Bishop: Mixtures of Gaussians p.430-435 → PDF p450-455
        (B,  450, 455),
        # Bishop: 10.1 Variational Inference (before 10.2 at p494) → PDF p482-493
        (B,  482, 493),
        # Bishop: 10.2 Variational Mixture of Gaussians (before 10.3 at p506) → PDF p494-505
        (B,  494, 505),
        # Bishop: Dirichlet p.687 → PDF p707
        (B,  707, 707),
        # Bishop: Gaussian-Wishart p.690 + Student's t p.691-692 + Wishart p.693 → PDF p710-713
        (B,  710, 713),
    ],
}


def extract_pages(src_path, start, end):
    """Extract pages [start, end] (1-indexed, inclusive) from src_path."""
    reader = pypdf.PdfReader(src_path)
    writer = pypdf.PdfWriter()
    n = len(reader.pages)
    s = max(1, start) - 1   # convert to 0-indexed
    e = min(n, end)          # inclusive 1-indexed → exclusive 0-indexed stop = e
    for i in range(s, e):
        writer.add_page(reader.pages[i])
    return writer


def compile_week(week_num, segments):
    output_path = os.path.join(BASE, f'week{week_num}.pdf')
    merged = pypdf.PdfWriter()

    for src, start, end in segments:
        reader = pypdf.PdfReader(src)
        n = len(reader.pages)
        s = max(1, start) - 1
        e = min(n, end)
        pages_added = 0
        for i in range(s, e):
            merged.add_page(reader.pages[i])
            pages_added += 1
        book = os.path.basename(src)
        print(f"  Week {week_num}: {book} pages {start}-{end} → added {pages_added} pages")

    with open(output_path, 'wb') as f:
        merged.write(f)
    print(f"  → Wrote {output_path}")


for week_num in sorted(weeks.keys()):
    print(f"\n=== Week {week_num} ===")
    compile_week(week_num, weeks[week_num])

print("\nDone.")
