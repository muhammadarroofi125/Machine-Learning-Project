
import numpy as np
import pandas as pd

from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.utils.validation import check_is_fitted


NUMERIC_COLUMNS = [
    "tenure",
    "MonthlyCharges",
    "TotalCharges"
]

INTERNET_ADDONS = [
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies"
]

ALLOWED_CATEGORIES = {

    "gender": ["Female", "Male"],

    "SeniorCitizen": [0, 1],

    "Partner": ["No", "Yes"],

    "Dependents": ["No", "Yes"],

    "PhoneService": ["No", "Yes"],

    "MultipleLines": [
        "No",
        "Yes",
        "No phone service"
    ],

    "InternetService": [
        "DSL",
        "Fiber optic",
        "No"
    ],

    **{
        column: [
            "No",
            "Yes",
            "No internet service"
        ]
        for column in INTERNET_ADDONS
    },

    "Contract": [
        "Month-to-month",
        "One year",
        "Two year"
    ],

    "PaperlessBilling": ["No", "Yes"],

    "PaymentMethod": [
        "Bank transfer (automatic)",
        "Credit card (automatic)",
        "Electronic check",
        "Mailed check"
    ]
}


def _check_schema(X):

    if not isinstance(X, pd.DataFrame):

        raise TypeError(
            "Masukan harus berupa DataFrame."
        )

    expected = (
        set(NUMERIC_COLUMNS)
        | set(ALLOWED_CATEGORIES)
    )

    if (
        not X.columns.is_unique
        or set(X.columns) != expected
    ):

        raise ValueError(
            "Skema harus berisi tepat 19 fitur asli."
        )


def quality_rule_masks(X):

    # Pemeriksaan skema awal
    _check_schema(X)

    masks = {}

    # Pemeriksaan fitur numerik
    for column in NUMERIC_COLUMNS:

        values = pd.to_numeric(
            X[column],
            errors="coerce"
        ).astype(float)

        valid = (
            np.isfinite(values)
            & values.ge(0)
        )

        if column == "tenure":

            valid &= (
                values.mod(1).eq(0)
                & values.lt(2**63)
            )

        masks[f"Numerik: {column}"] = ~valid

    # Pemeriksaan kategori yang diizinkan
    for column, allowed in ALLOWED_CATEGORIES.items():

        values = X[column]

        if column == "SeniorCitizen":

            values = pd.to_numeric(
                values,
                errors="coerce"
            )

        masks[f"Kategori: {column}"] = (
            ~values.isin(allowed)
        )

    # Konsistensi layanan telepon
    masks["Konsistensi: PhoneService-MultipleLines"] = (

        X["PhoneService"].eq("No")

        != X["MultipleLines"].eq("No phone service")

    ).fillna(True)

    # Konsistensi enam layanan tambahan internet
    for column in INTERNET_ADDONS:

        masks[
            f"Konsistensi: InternetService-{column}"
        ] = (

            X["InternetService"].eq("No")

            != X[column].eq("No internet service")

        ).fillna(True)

    return pd.DataFrame(
        masks,
        index=X.index
    ).astype(bool)


def charge_context_flags(X):

    # Pemeriksaan kewajaran biaya
    # Tidak digunakan untuk menolak observasi

    _check_schema(X)

    tenure = pd.to_numeric(
        X["tenure"],
        errors="coerce"
    )

    charges = pd.to_numeric(
        X["TotalCharges"],
        errors="coerce"
    )

    return pd.DataFrame({

        "Tenure nol, TotalCharges positif":
            tenure.eq(0) & charges.gt(0),

        "Tenure positif, TotalCharges nol":
            tenure.gt(0) & charges.eq(0)

    }, index=X.index).fillna(False)


class TelcoDataValidator(
    TransformerMixin,
    BaseEstimator
):

    @staticmethod
    def _validate(X):

        # Memeriksa seluruh aturan wajib
        masks = quality_rule_masks(X)

        counts = masks.sum()

        failures = counts[counts.gt(0)]

        if not failures.empty:

            details = "; ".join(
                f"{rule} ({count})"
                for rule, count in failures.items()
            )

            raise ValueError(
                "Aturan kualitas dilanggar: "
                + details
            )

        # Mempertahankan data masukan asli
        data = X.copy(deep=True)

        # Menyeragamkan tipe data numerik
        for column in ["tenure", "SeniorCitizen"]:

            data[column] = pd.to_numeric(
                data[column]
            ).astype("int64")

        for column in [
            "MonthlyCharges",
            "TotalCharges"
        ]:

            data[column] = pd.to_numeric(
                data[column]
            ).astype("float64")

        return data


    def fit(self, X, y=None):

        # Memastikan data pelatihan memenuhi aturan
        self._validate(X)

        # Menyimpan skema pelatihan
        self.feature_names_in_ = np.asarray(
            X.columns,
            dtype=object
        )

        self.n_features_in_ = X.shape[1]

        return self


    def transform(self, X):

        check_is_fitted(
            self,
            "feature_names_in_"
        )

        _check_schema(X)

        if list(X.columns) != list(
            self.feature_names_in_
        ):

            raise ValueError(
                "Nama atau urutan kolom berbeda "
                "dari data fit."
            )

        return self._validate(X)


    def get_feature_names_out(
        self,
        input_features=None
    ):

        check_is_fitted(
            self,
            "feature_names_in_"
        )

        if (
            input_features is not None
            and list(input_features)
            != list(self.feature_names_in_)
        ):

            raise ValueError(
                "Nama fitur tidak sesuai."
            )

        return self.feature_names_in_.copy()
