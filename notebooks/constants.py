numerical_main_t = ['wgt_t', 'hgt_t', 'bmi_t', 'sbp_t', 'dbp_t', 'tc_t', 'ldl_t', 'hdl_t', 'glc_t',
                    'tg_t', 'a1c_t', 'crt_t', 'egfr_t', 'tsh_t', 'uacr_t']

numerical_1m_t = ['a1c_1m_t', 'crt_1m_t', 'egfr_1m_t', 'glc_1m_t', 'hdl_1m_t', 'int_1m_t', 'ldl_1m_t',
                  'tc_1m_t', 'tg_1m_t', 'tsh_1m_t', 'uacr_1m_t']

numerical_t = numerical_main_t + numerical_1m_t

outcomes_t = ['y_acs_t', 'y_aemb_t', 'y_cvdeath_t', 'y_death_t', 'y_hf_t', 'y_inp_t', 'y_stk_t']




interesting_vars = ["age", "sex", "wgt", "hgt", "bmi", "sbp", "dbp", "tc", "ldl", "hdl", "glc", "tg"]


time_variables = ["a1c_t", "a1c_1m_t", "bmi_t", "cancer_t" , "carotd_t", "cd_t", "copd_t", "crt_t", "crt_1m_t",
                  "dbp_t", "dlp_t", "egfr_t", "egfr_1m_t", "ep_pc_t", "ep_pc_sc_t", "ep_sc_t", "esrd_t", "flt_t",
                  "glc_t", "glc_1m_t", "hdl_t", "hdl_1m_t", "hf_t", "hgt_t", "hta_t", "int_1m_t", "ldl_t",
                  "ldl_1m_t", "mi_or_ua_t", "pad_t", "px_cas_t", "px_cd_t", "px_cos_t", "px_pci_t", "sbp_t",
                  "slap_t", "smk_cur_t", "smk_for_t", "smk_nan_t", "smk_nev_t", "stk_t", "t1d_t", "t2d_t",
                  "tc_t", "tc_1m_t", "tg_t", "tg_1m_t", "tsh_t", "tsh_1m_t", "tx_aa_t", "tx_ac_t", "tx_acei_t",
                  "tx_ap_t", "tx_arb_t", "tx_arni_t", "tx_bb_t", "tx_ccb_t", "tx_dig_t", "tx_dpp4i_t", "tx_glp1a_t",
                  "tx_ins_t", "tx_ivra_t", "tx_loop_t", "tx_loop_oth_t", "tx_met_t", "tx_mra_t", "tx_nit_t",
                  "tx_sglt2i_t", "tx_stn_t", "tx_sulf_t", "tyrd_t", "uacr_t", "uacr_1m_t", "vhd_t", "wgt_t",
                  "y_acs_t", "y_aemb_t", "y_cvdeath_t", "y_death_t", "y_hf_t", "y_inp_t", "y_stk_t"]

numerical_main = ["wgt", "hgt", "bmi", "sbp", "dbp", "tc", "ldl", "hdl", "glc", "tg", "a1c", "crt", "egfr",
                  "tsh", "uacr"]

numerical_1m = [ "a1c_1m", "crt_1m", "egfr_1m", "glc_1m", "hdl_1m", "int_1m", "ldl_1m", "tc_1m", "tg_1m",
                        "tsh_1m", "uacr_1m"]

numerical_variables = numerical_main + numerical_1m

categorical_variables = ["age_hipaa"]

outcomes = ["y_acs", "y_aemb", "y_cvdeath", "y_death", "y_hf", "y_inp", "y_stk"]

comorbidities = ["cancer", "carotd", "cd", "copd", "dlp", "esrd", "flt", "hf", "mi_or_ua", "pad", "slap", "stk",
            "t1d", "t2d", "tyrd", "vhd", "hta"]

diseases = comorbidities + outcomes

surgeries = ["px_cas", "px_cd", "px_cos", "px_pci"]

medications = ["tx_aa", "tx_ac", "tx_acei", "tx_ap", "tx_arb", "tx_arni", "tx_bb", "tx_ccb", "tx_dig", "tx_dpp4i",
               "tx_glp1a", "tx_ins", "tx_ivra", "tx_loop", "tx_loop_oth", "tx_met", "tx_mra", "tx_nit", "tx_sglt2i",
               "tx_stn", "tx_sulf"]

others = ["female", "ep_pc", "ep_pc_sc", "ep_sc", "smk_cur", "smk_for", "smk_nan", "smk_nev"]

binary_variables =  surgeries + medications + others + diseases