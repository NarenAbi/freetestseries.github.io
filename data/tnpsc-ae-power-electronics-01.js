// TNPSC AE (Electrical) – Power Electronics and Drives. Converted from the author's question paper and solution bank PDFs.
(window.TEST_DATA = window.TEST_DATA || {})["tnpsc-ae-power-electronics-01"] = {
 "id": "tnpsc-ae-power-electronics-01",
 "exam": "TNPSC AE",
 "title": "Power Electronics and Drives – Test 1",
 "duration": 90,
 "negativeFraction": 0,
 "answerNotKnown": true,
 "instructions": [
  "100 questions on Power Electronics and Drives, covering power devices, rectifiers, choppers, inverters, AC controllers, UPS and electric drives. 90 minutes.",
  "Learn the waveforms and the formulas follow naturally — this test will make them second nature.",
  "Each question carries 1½ marks (150 marks in all) and has five options, (A) to (E). Choose (E) Answer not known only if you really cannot work it out. There is no negative marking.",
  "The timer keeps running even if you close the page. The test submits itself when the time is over.",
  "After you submit, read the solutions carefully — they explain every step and turn each question into quick revision."
],
 "sections": [
  {
   "name": "Power Electronics and Drives",
   "questions": [
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A power diode differs from a signal diode in that it has",
     "options": [
      "An additional lightly doped n<sup>−</sup> drift layer to withstand a high reverse voltage",
      "A gate terminal for turn-off",
      "Three PN junctions",
      "A lower forward voltage drop"
     ],
     "answer": 0,
     "explanation": "A power diode has a P<sup>+</sup> N<sup>−</sup> N<sup>+</sup> structure. The lightly doped N<sup>−</sup> drift region absorbs the depletion layer under reverse bias.<br>The thicker this layer, the higher the reverse breakdown voltage, at the cost of a higher on-state drop and a longer reverse recovery time.<br>A power diode is an uncontrolled, two-terminal device."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The reverse recovery time of a power diode is the time",
     "options": [
      "Taken for the forward voltage to reach its steady value",
      "Between the instant the forward current falls to zero and the instant the reverse current decays to 25% of its peak value",
      "For which the diode conducts in each cycle",
      "Taken by the diode to reach its rated temperature"
     ],
     "answer": 1,
     "explanation": "When a conducting diode is reverse biased, the stored minority charge must be removed before it can block.<br>The current reverses, reaches a peak I<sub>RM</sub> and then decays. The reverse recovery time t<sub>rr</sub> = t<sub>a</sub> + t<sub>b</sub> is measured from the zero crossing of the current to the point where the reverse current has fallen to 25% of I<sub>RM</sub>.<br>Fast-recovery and Schottky diodes have a small t<sub>rr</sub> and are used in high-frequency circuits."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A DIAC is a",
     "options": [
      "Three-terminal unidirectional device",
      "Four-terminal bidirectional device",
      "Two-terminal unidirectional device",
      "Two-terminal bidirectional device used to trigger a TRIAC"
     ],
     "answer": 3,
     "explanation": "A DIAC has two terminals and no gate. It conducts in either direction once the applied voltage exceeds its breakover voltage (about 30 V).<br>It is used as a triggering device in the gate circuit of a TRIAC, in lamp dimmers and fan regulators, because it gives sharp, symmetrical trigger pulses."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A silicon controlled rectifier has",
     "options": [
      "Two layers and one junction",
      "Three layers and two junctions",
      "Four layers and three junctions",
      "Five layers and four junctions"
     ],
     "answer": 2,
     "explanation": "An SCR is a four-layer PNPN device with three junctions J<sub>1</sub>, J<sub>2</sub> and J<sub>3</sub> and three terminals: anode, cathode and gate.<br>It is a unidirectional, latching device: it is turned on by a gate pulse but cannot be turned off through the gate."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The static V-I characteristic of an SCR with zero gate current is shown in the figure. The voltage marked X is the",
     "options": [
      "Forward breakover voltage",
      "Holding voltage",
      "Reverse breakdown voltage",
      "On-state voltage drop"
     ],
     "answer": 0,
     "explanation": "In the forward blocking state only a small leakage current flows, because the middle junction J<sub>2</sub> is reverse biased.<br>When the anode voltage reaches the forward breakover voltage V<sub>BO</sub>, junction J<sub>2</sub> breaks down and the SCR switches to the conduction state, with a low on-state drop. X is the voltage at which this switching occurs, i.e. the forward breakover voltage. A gate current lowers the voltage at which the SCR turns on.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAuQAAAH0CAIAAAD6+K80AAAACXBIWXMAAB7CAAAewgFu0HU+AAAgAElEQVR4nOzdeVxU5f4H8IdFQAEFERkEBQ3ZlJHcMFABQXDBXREwo7T15lZaabmh3crKay5pZmmpUEpqKOaC/dRUFDVNEBA1GBIE2URgAGVgfn88t+eeZmAYZJhzhvm8/+h15szhzJchmI/PaiCXywkAAACAUBnyXQAAAACAKggrAAAAIGgIKwAAACBoCCsAAAAgaAgrAAAAIGgIKwAAACBoCCsAAAAgaAgrAAAAIGgIKwAAACBoCCsAAAAgaAgrAAAAIGgIKwAAACBoCCsAAAAgaAgrAAAAIGgIKwAAACBoCCsAAAAgaAgrAAAAIGgIKwDaJpPJ+C4BAECXIKwAaJVUKl28eDHfVQAA6BKEFQCtSkhI2LRpk1Qq5bsQAACdgbACoFXr1q0jhCQkJPBdCACAzjCQy+V81wCgL9LS0sRiMT3Grx4AgJrQsgKgPd988w07TktL47ESAAAdgrACoCVSqXTTpk3sITe4AACACggrAFqiME4Fw2wBANSEMSsAWjJgwIDU1FTumdjY2KioKBVfUl9fn5SUpHDS3Nx8xIgRmq8PAECoEFYAtIE7tJYRi8U3btxQ8VUymWzdunWZmZk///yzVCq1t7cfO3bssGHDXnnllbYsFgBAWBBWALRh4cKF3AErTGpqqpeXV7Nf3r9///T09FmzZu3du7cNqgMAEDSMWQFocwpDa7kwzBYAoFkIKwBtTsUScBhmCwDQLIQVgDZHV61tClazBQBQDWEFoG2lpaUpTAJSoDrKAAAAwgpA22p2VEpqaqrAV7ONi4sbMGBAVFTUwoUL0WkFANqHsALQhlQMreUS+DDbxMTE1NTUH374YdOmTcXFxXyXAwB6B2EFoA2pOR5Fh4bZ2tra8l0CAOgdhBWANqT+eBQhD7M9ffo0OzY3N+exEgDQTwgrAG2l2aG1XK0cZpubm3v16tWamprW3KQphYWF9EAkErXF/QEAVENYAWgrLRqJ0sphtuPHjx8yZMiePXue+g5N4fZPBQYGavz+AADNQlgBaCsbN26UK2HPKj+lzrr7jfrjjz9sbW07der03XffaaZ0DoyoBQDeIawA6Ly9e/e++uqrkydPvnjx4u3bt9vuhcLCwtru5gAATUFYAdBtDQ0NR44cmThx4uzZswkh33//vWbvn5ycrNkbAgC0FMIKgG47ffr0oEGDzM3NR48eLRKJ9uzZ09DQ0Eav9dQdVQAArYGwAiBctbW1fn5+NjY26enphJDY2FgHB4dZs2Zxr9m7d29UVBQhxMjIKDIy8t69e9yZxq2XkpLCji0tLTV4ZwAANSGsAAiXmZnZhQsXSktL2SDc/Pz82NhYdkFtbe3p06eDgoJkMplMJouMjCSEaHaYLXeALVaEAwBeGHCnJwBAWzMwMKAHGvnV279//zvvvGNvb8/OZGVlPXnypLCwUFOtIAMGDGCrxeDPBQDwAi0rADps7969u3fvvsTx9ttvV1dXx8fHa+ol1F/XDgCgjSCsAOiqsrKymzdvjhgxgnsyIiKCaG5OkEwmY8e0jwkAQPsQVgB01b59+6ZMmWJo+I/f4r59+w4cOPDcuXPZ2dmtf4m8vLzW3wQAoJUQVgB0T01Nzbx58z766KOLFy/GxMSw86WlpfPnzy8vL5fL5TNnznz33Xc1+KK+vr4avBsAgPowwBZAqzQ7wLatxcXFsZnSsbGxdI40AICWoWUFANTi5OTEdwkAoKcQVgCgSdwV4RwcHHisBAD0GcIKADSJuyKcubk5j5UAgD5DWAGAJtFl/iksXwsAfMEAWwCt0q0BtqxaoiMFA0C7hJYVAGgcVoQDAIFAWAGAxmFFOAAQCIQVAGgeVoQDAB4hrABA45KTk9lx165deawEAPScMd8FAIAOwIpw6jh06FBpaSkhxMzM7Pnnn+e7nP958uTJ7t276XHv3r2DgoL4rQegpRBWAKBxd+/eZceaWhHu22+/5a7doszBwWH27NkaeS3tc3d3v3nzZkREhLW1taDCirGxcb9+/U6cOBETEzNt2rS2Ditnz56Nj49///33e/To0aYvBPoDYQUAGnfr1i12rKkV4YYOHXrz5s1FixYVFRUFBgZ6enoSQhoaGmQyWXV1dUZGhomJie6GFQ8PDw8PDwHOnDI0NHzuuefq6+u52162nfnz56elpZmamq5fv14LLwf6AGEFABrHbQLR1IpwXl5eXl5eMTExRUVFUVFRL7/8MvfZs2fPvvfeexp5IdCalJSUQYMGGRv/79Nk7ty5O3funDZtGo9VQTuDAbYA0LhTp05p+RVdXV21/IptgbuSnqC0RWElJSWjRo2qqqrinly4cOGNGzcwgww0CGEFAJqhtX4Ne3v7r7/+WuHk48eP79+/X1FR0eyXV1VV1dXVtaaAhoaGioqKZtfqraurk0ql3DO1tbX379+vra0lhHTo0EHNl6NfVVpaWl9fr/xsfX39gwcPSkpKmq3n0aNHlZWVTT1bUVFRWFhYX1+vfmHK5HJ5aWnp/fv3Fb7xL774orq6Wv37qP/TLCoqevLkSYsLhXYKYQUAGiGRSHh5XbFYzI5TUlKCgoLs7OzGjBnTu3dvV1fX7du306dkMtnzzz8vFovd3d2zs7NPnDgRFBTUuXPnVatWDR061N3dvV+/fhMnTjx79myjr7Jw4cKRI0d6eHjMmDGDrn0XExPj5ORkZ2c3bNgwKyursLAw9g589NFH9J4//vhjZmbmCy+80KVLlz179tBnL1686O/v36VLF39/fy8vLycnp8ePHzf7bZ44ccLX19fOzi40NNTLy6tjx450+A6Vn58/e/bsbt26jRo1auDAgd27d1+8eDHLBF988YWPj4+7u/uOHTu2b98+YMAAKyurLl26BAUFlZSUcF/l+++/9/DwsLe3DwgIcHV1nTRpEnvqzJkzoaGh7u7uoaGh9MydO3fCw8PpW3r+/Hl25aNHjxYtWmRnZzd48OBRo0Z169atW7duO3bsuHfvXnR09H/+8x9CCH1/Pv30U0LIvHnzhgwZ4u7uvnHjRm4xKn6ahJC5c+fSl/7tt9+WL1/u6OhoZ2dnbm4+b9487PMAhBAiBwAt0pVfvZycHFZqTEyMZm/u5uZGCNmxYwf35PPPP899eP78eVNT03HjxtGmjrq6uiVLlhBCVqxYwa6ZOXMmIcTX1zcoKOiNN96wsLDIzMw8c+YMIWTQoEHcu50+fTosLKyhoYGdOXDgwODBg9nDadOmffHFF/X19fSlCSH+/v7s2W3bthFCvL29fXx8XnrpJQ8Pj23btsnl8nPnzpmamvbr1y8nJ4ddbGRkZGNjo+Lb37Nnj4GBwdSpUysrK+mZCxcuGBsb0+PS0tJevXo5Ozv/+eef9Ex8fLyxsXFAQAAtj9UzfPjwnTt3njp1KjEx0cfHhxCyYMEC9io0OsycObOqqoqeOXfuHCFk2rRp9OHDhw8JIc888wy3tujoaELIsWPH6EOpVDpgwIBOnTolJSXRM5WVlVOnTl27dm1NTU1OTg6d037jxo2cnJyysjJueR988AG7rfo/zejo6H379p05c2b37t0ikYgQcvDgQRVvJugJof/FBGhndCWsHD16lJUaGxur2Zsrh5X6+noLCwvuNYMHDyaEZGdnc6/p06ePkZFRbm4uPUM/3o4fP04ffvbZZzk5OQ0NDc7OzoSQW7dusa+lV549e5adiYiI+M9//sMefvrppyw6yOXyHj16dOjQ4cmTJ/Qh/fRdunQpfXj69On4+Hi5XP7ss88SQpKTk7mVqw4rFRUVnTt37ty586NHj7jnvby86AH9FN+1axf32RdffJH7g1BOA2lpadyIVlRUZGpqam1tzZKK/KnCyurVqwkhq1at4l6zb9++tWvX0uNnnnmGEPLw4UPuBcrlqf/TZKlILpdv3ryZELJ48WI56D10AwFAI8rLy9mxlZVVW7zEa6+9Zvw3ExMT7iDNe/fuXb16tVevXr1792YnDQ0Nx4wZU19fn5CQwL2PkZERPViyZImzs7OBgcGsWbMIIXFxcfT8o0ePDh8+TAhhC6PV1NQcO3YsIiKC3eSdd96xsLBgDy0tLZUHprAXCggImD59+p9//nn9+nWRSPTcc8+p/10nJiZWVFTQTivu+R9//JEeHDx4kBDi7+/PfXbcuHGEkAMHDjR1Wxoa6JJ0hJDDhw8/fvw4NDS0lXPO6Xs4depU7snx48e3aHp5i36aXArfFOgzhBUAaAR3RTjucAoN2rRpU/nfysrKOnXqxJ5KT08nhDg6Oip8Cf20y8zMVH3nF154gXDCyv79+wMDA01MTOLj4+kY2GPHjg0ePNje3p77VRUVFb///ntSUtLhw4cVprc0ijZm0FYi9dGvUp73RN/k2tra7OxsovS9N/uN05k+8r+b7p6uNgWPHz++ffu2crXm5uYtWtH4qX+aCt8U6DOEFQBoBHdFuDZiampq8bfOnTuPGDGCPUWzgpmZmcKX0ECjYuYL5erqOnTo0Lt3716+fJkQsnv37kWLFk2YMKGiooL+O37//v1RUVHs+kePHk2fPt3W1nbVqlXHjh27evWqOoNkHz16RAhRaCBpFp0Iw01mXPQbNzQ0VJi5o+Y33sraFNCXMzAwUP5BtEgrf5oABIvCAUCjuCvC0SEgbe348ePsmHZeKCeGmpoaot5yui+88MLly5fj4uK6desmkUiCgoJqa2sPHDiwe/fuiRMnnjp1ijsVZcmSJQcOHIiLi2OTtPfv368ws0aZiYlJo0WqRjubmvqEpt8aXdKXu8ya+t94a2prtFS5XC6VSlvTndT6nyYAWlYAoBHaXxGOi/Zf5OfnK5zPzc0l6q0dFxER0aFDh3379u3atWvWrFmGhoZjx461s7M7efLkrl276GRjdvGvv/5KCAkLC2tRkb169SL/7C9Th7u7OyHk5s2bjT7bsWPHnj17EqXvXf1vvDW1KTAzM6PdPU1Vq6bW/zQBEFYAQJXg4GDtv2ifPn369esnkUgUPuHUTxU2Njbjxo0rLCxcv349HcJibGwcFRUlk8neffddOgKXoWMjWrqg3KBBgzp37pydnX39+nX1v2rcuHEmJia//vrrn3/+2egFEydOJIRcuHCBe5JmxwkTJqj5KoGBgYSQo0eP0taLRllYWBgZGZWUlDQ0NDR1zZQpUwghyiv1MYaGhoSQRhe1Y1r/0wRAWAEARdwV4TS1K1BLffbZZ4aGhu+9955MJqNnNmzYkJGR8dprr6n5b3GaUfr168cGCNMJwMbGxuPHj+deSWcgr127tqioKCsra+vWrYWFhc3e38zM7O233yaEREVFXblyhXaX/Prrr6oHhHbv3n3FihV1dXUhISFHjhyhS71VV1dfv369qKiIEPL+++/b2Nj8+9//ZrNgkpOTd+3aJRaL6XekDl9f38DAwAcPHkRGRv7111+EkJKSEoUAZGxs7Onp+ejRo6VLl965c+fWrVsnT57MysriXrNs2bIePXrs3Llz4cKFdOJxfX19QUHBlStX6AV0O246EkjFtJ3W/zRB3/E5bxpA/+jEr17brQi3fv16b29vOge4a9euPj4+s2fPburihIQEFxcXZ2fnCRMmeHl5denSZeXKlTKZTC6X19XVRUdH29jYEELEYvHcuXMVli2Ry+WPHz+2trbetGkT9+Szzz770ksvKVyZkZHBprdYWVmtW7eOTtYNCQm5cOHCJ598Qj9QHR0dIyIirl27xr6wvr5+6dKldOiooaGhmZnZwoULe/XqZWRkNHny5Nu3bzf1rW3dupV+zBNCjIyMjIyMQkND7927R59NT0/39/e3trYeN27ciBEjOnbsGBkZSdfdl8vlmzZtovX07Nnztddek8vlp06dogvRmpiYTJ8+PS8vTy6Xl5aWTpo0iTYaGRoa2tnZrVq1ir7t0dHRdH25X3/91drampbh6Oi4evVqOmrH29v722+/pS+Xk5MzceJE+iOj/3VwcNiyZQt99vDhw6ampvQl/P3979y5M3v2bDrlmL5dNMap/mnK5fKXX36Z/jSfffbZzZs3y+XyzZs3e3t7E0K6d+/++uuvN/VOgp4wkGNWGIAWsc3khPyr98svv7C2h9jYWO7EGe3LyckpKiqytLR0dXXljjlVR3p6urOzM3cIZ3Z2dqdOnejSqFxPnjyh2cLd3b2le+hUV1dnZWXRr21qmk+jsrOzS0pKunbt2rNnT/qRz1VUVJSbm9uhQ4e+ffs+9SjUkpKSnJycTp06ubu7s3ViFIq/ffu2paUlTRhNqayspCvqOjo6KjS2lZSU/PXXXw4ODnZ2ds3W05qfJugzhBUArdKJsBIXF8dGdZw/f97Pz4/fegBAz2HMCgAo4s4iYb0VAAB8QVgBAEXcFeGwDAYA8A5hBQAU0fXRKb5mAwEAMBizAqBVOjFmhRVJhF0nAOgJtKwAwD+wlTAIIWz5eQAAHiGsAMA/5OXl8V0CAMA/IKwAQJN8fX35LgEAAGEFAP4pOTmZHXft2pXHSgAAKIQVAGgSW4QeAIBHCCsA8A8pKSnsGCvCAYAQIKwAwD8UFxezY6wIBwBCgLACAP+AFeEAQGiwKByAVgl/UThWoUgkKigo4LcYAACClhUA4JJKpew4MDCQx0oAABiEFQD4H+6AFQAAgUBYAYD/qaysZMdhYWE8VgIAwCCsAMD/pKWl8V0CAIAihBUAaJyXlxffJQAAEIKwAgBciYmJ7NjS0pLHSgAAGIQVAGico6Mj3yUAABCCdVYAtEzg66yw8ohQKwQAPYSWFQBohFgs5rsEAID/QlgBgP/iLrLSr18/HisBAOBCWAGA/+IuX+vu7s5jJQAAXAgrAPBfGRkZ7NjFxYXHSgAAuBBWAOC/ysvL2bGVlRWPlQAAcCGsAMB/paSksGNPT08eKwEA4EJYAYD/4g6wNTc357ESAAAuhBUA+K/09HR2bGtry2MlAABcWBQOQKuEvCgcq00kEhUUFPBbDAAAg5YVACDkn/OWAwMDeawEAEABwgoAEPLPASsAAIKCsAIAhBCSn5/PjsPCwnisBABAAcIKABBCSG5uLt8lAAA0DmEFAAghpKysjB37+vryWAkAgAKEFQAghJDk5GS+SwAAaBzCCgAQ8s8Bts7OzvwVAgCgCOusAGiVYNdZYYUR4dUGAHoOLSsAQGQyGTuOjIzksRIAAGUIKwBA8vLy+C4BAKBJCCsAQCorK9kxFlkBAKFBWAEAkpaWxncJAABNQlgBACyyAgCChrACAFhkBQAEDWEFALDICgAIGtZZAdAqYa6zgkVWAEDI0LICoO+wyAoACBzCCoC+wyIrACBwCCsA+g6LrACAwCGsAOg7LLICAAKHsAKg7+7evcuOscgKAAgQwgqAvrt16xbfJQAAqIKwAqDv0tPT2TEWWQEAAcI6KwBaJcB1VlhJIpGooKCA32IAAJShZQVAr0mlUnYcGBjIYyUAAE1BWAHQa9yF9m1tbXmsBACgKQgrAHotIyODHfv4+PBYCQBAUxBWAPRaeXk5O7aysuKxEgCApiCsAOi1lJQUduzp6cljJQAATUFYAdBrGLMCAMKHqcsAWiW0qcv29vaFhYX0WCAlAQAoQMsKgF5jSUUsFvNbCQBAUxBWAPSXRCJhx/369eOvEAAAVRBWAIAQbGEIAAKGsAKgv5KTk9lx165deawEAEAFhBUA/VVWVsaOvby8eKwEAEAFhBUA/cVtWbG0tOSxEgAAFRBWAPRXeno6O3Z2duavEAAAVbDOCoBWCWqdFVYMEUY9AACNQssKgJ6SSqXsODIyksdKAABUQ1gB0FNYaB8AdAXCCoCeysjIYMc+Pj48VgIAoBrCCoCeKi8vZ8dOTk48VgIAoBrCCoCeSkxMZMcODg48VgIAoBrCCoCe4o5ZcXR05LESAADVMHUZQKuEM3UZ85YBQFegZQVAH8lkMnYcHBzMYyUAAM1CWAHQR3l5eewY85YBQOAQVgD0UX5+PjsOCwvjsRIAgGYhrADoo9zcXHZsZWXFYyUAAM1CWAHQRykpKezY09OTx0oAAJqFsAKgj7DWPgDoEExdBtAqgUxdxrxlANAhaFkB0DuYtwwAugVhBUDvYN4yAOgWhBUAvYN5ywCgWxBWAPQO5i0DgG5BWAHQO9z9ljFvGQCED2EFQO9g3jIA6BZMXQbQKiFMXca8ZQDQLWhZAdAvUqmUHUdGRvJYCQCAmhBWAPQL+oAAQOcgrADol4yMDHbs4+PDYyUAAGpCWAHQL+Xl5ezYycmJx0oAANSEsAKgX7jzlh0cHHisBABATQgrAPolPT2dHTs6OvJYCQCAmjB1GUCreJ+6zAoQiUQFBQW81AAA0CJoWQHQI9ypQIGBgTxWAgCgPoQVAD3CXWTF3d2dx0oAANSHsAKgR5KTk9mxi4sLj5UAAKgPYQVAj9y9e5cde3l58VgJAID6EFYA9MitW7fYsUgk4rESAAD1YTYQgFbxOxvI3t6+sLCQxwIAAJ4CWlYA9IVMJmNJRSwW81sMAID6EFYA9EVeXh477tevH4+VAAC0CMIKgL7Iz89nx2FhYTxWAgDQIggrAPoiNzeXHVtZWfFYCQBAiyCsAOgL7haGnp6ePFYCANAiCCsA+gJbGAKAjsLUZQCt4nHqMrYwBAAdhZYVAL2ALQwBQHchrADoBbbCCsEWhgCgaxBWAPRCWloaO8YWhgCgWxBWAPRCSkoKO/b19eWxEgCAlkJYAdAL3DErtra2PFYCANBSmA0EoFV8zQZir6v9lwYAaCW0rAC0f1KplB0HBwfzWAkAwFNAWAFo/7h9QFi7FgB0DsIKQPuXnJzMjn18fHisBADgKSCsALR/d+/eZcdeXl48VgIA8BQQVgDav1u3brFjkUjEYyUAAE8Bs4EAtIqX2UCYCgQAOg0tKwDtHKYCAYCuQ1gBaOcwFQgAdB3CCkA7h6lAAKDrEFYA2jnuVCC0rACALkJYAWjngoKCYmJi6PGzzz5rYGAwevToCxcu8FsVAID6MBsIQKv42htozZo1t27dSk9PT01NJYTExsZGRUWxZyUSSe/evYODg21tbX19fbt27erl5WVpaeno6GhsbKzNOgEAlCGsAGgVX2GFi84PMjc3Z2doWGn04tTUVO46clKptLi42NnZuY1rBAD4H/ybCUDvcGMK5ezsLJfLaRDJz8/Pzc29e/cubYmxtLTkXpmQkDBr1ix6HBkZSQgJCwsjhPj6+qIZBgDaCFpWALRKCC0rrXHhwoUvv/ySdSdx1dXVccNKWlpaWlqar68vIQQtMQDQGggrAFql62GFq7i4WCqVZmRklJeXp6SkbNy4kftsVFTUDz/8wD3DWmK4w2UAAJqFsAKgVe0prKh24cKF3NzclJSU4uLi06dPFxYW0vPBwcFJSUncK9esWVNaWurj42NlZeXp6Wlubm5ra8tHyQAgUAgrAFqlP2FFGW2JqaysVNj5mbt1ESMSiT744IN58+ZpqzoAEC6MhgMALbG1tW20yaSoqIh1JyUmJhJCfvjhB9YSw8hksg4dOohEosDAQFtbW7TEAOgPtKwAaJU+t6y0lFQq5U5cKi4u7t69e6NXKiwbI5PJ8vLybG1tlec9AYAuQssKAAiUQtSwtbWlCU8ikZC/9zyiLTEK/UqZmZlisZgei8Xifv36ubu7u7i4ODk5+fj4YH41gM5BywqAVqFlRQskEsn7779PCFGYjkQIycnJ4c6jlkgkycnJTk5ODg4OaIkBECyEFQCtQljRMtolVFlZmZaWRggJDw/ntqxs2bJl/vz53OtZS8zKlSu1XSsANAFhBUCrEFYEhbaslJWVJScnFxcXnzp1ij2l8APasmVLcnIyNk4C4AXCCoBWIawIHG2JIUqr7o4ePZobZZiYmBi0wQC0NfyzAADgf4yNjRvdHODYsWOsO4ltnJSamnrr1i2FK2kexRbWABqElhUArULLSrs3YMAA5Y2TSBPzqwk2TgJQA2I+AIAm3bhxgxCivIW1k5MT97K8vLzevXuzh9wtrCdNmoR5SQBcaFkB0Cq0rAAllUrXr1/PupO4TzU6v5oQgi2sQW8hrABoFcIKNIq7hbVCy0pcXNysWbMUrqctMTt27EAbDOgDhBUArUJYgZaSSqVnz54tLy9X3sK60fnV2DgJ2h+EFQCtQlgBjaAtMQpdQlFRUcqL9hJCRCJRQUEB94zCvksAAoewAqBVCCvQprjdSWwL68jIyLi4OO5ldMoStrAGXYGwAqBVCCsgBE21wSjHmgsXLmDjJOAdwgqAViGsgKAobGH95ptv+vn5sWelUqmFhQV7yN3C2tfXF/OSQGsQVgC0CmEFdIhUKk1ISGDdSdynFNa4Ky4u3rZtm4uLC7awhraAsAKgVQgroLu4W1grzK++cOHC8OHDFa6nLTEbN27EOBhoJYQVAK1CWIF2SSqVZmdnp6WlKW9hrbDGXVxc3K5du7BxErQIwgqAViGsgP6gLTEKQ1vWrFmzatWqRq9X+KUoLi62trZGiAGCsAKgZQgrANzuJO4W1gq/FGzKksIW1iKRCP1K+gZhBUCrEFYA1LRly5YdO3Yob2GtPL86Li4OGye1bwgrAFqFsALQUgpbWHft2nXevHncC9ivFcW2sHZycuLOxAbdhbACoFUIKwAaFxcXx+1OYucV5ldLpdJXXnklLCyMYAtrXYOwAqBVCCsAbY3tOeDp6cmNIxKJpHfv3srXR0ZGLlu2zMvLS3slQgshrABoFcIKAF/owF66cZLCFtYK86svXLgwffp0bJwkHAgrAFqFsAIgNMpzpOPi4mbNmtXoxUVFRdzIIpVKq6urEWLaGsIKgFYhrADoika3sFb4zWXLxihvYY0BMRqEsAKgVQgrAO3Jli1bkpOTlbewFolEBQUF3DMXLlwghChsnFRcXIxWGXUgrABoFcIKQHvF3cK6rKxMYX61vb09HR9Dubu719TU5ObmxsfHT6ROnX4AACAASURBVJ8+XbuV6h6EFX30zTff0IPBgwd7e3s3es3hw4eLiooIIYaGhnPmzNHUSyckJBQXFxNCevbsGRoaqqnb6hCEFQD9RBeyS0xMlEqlhw8f5j6FvwbN0vc9F7Kysg4dOqRw0sjIyMLCok+fPr6+vpaWlrwU1qY8PT23b9++e/futWvXNhVW3Nzc6urqoqOja2trNRhW+vbtm5WV9d5774WGhqoIK3/99de6deuioqKwoBMAtA/h4eEnT55UWAmGkkgkGOCimiHfBfBMJBINHDgwJydn2bJlH374YV5eXl5eXlZWVnx8/IQJE2xtbZcuXdrQ0MB3mRrm6+s7ZMgQ1de4ublNmzbNzMxMsy/t6ekZEhLS7GWff/751q1bFyxYoNlXBwDQPolEsmbNmg4dOowfP145qRBC2BAWaIq+t6x06dIlJCSkrKzs66+/trKy2rJlC3sqOzt75MiR69at69Sp08qVK3ksUg9Nnz79zJkzc+fO5bsQAICnVFxcvG/fvka3N6JiYmIWL15sYWGBMbbN0vewokKfPn3eeuutJUuWfPvtt+01rChsqCEcI0eObOrX++nIZDJsNA8AWtBsRhGJRG+88cbixYvRoKI+/PlWxcPDgxBy7969hoYGQ0PFLrOKigqpVGpra/vUn4L19fVFRUWdOnXq0qWLisuqqqpMTU07dOhAH0ql0srKyq5du5qYmChf3KKq6D3r6upKS0ttbGzYS6ijqqqqoqLC2tq6Y8eOTV1TUVFRWVlpbm5uZWWl/p3VUVtbK5VKbWxsGn32yZMnJSUlZmZmXbt2vXPnzocffmhiYrJjxw7N1gAAwKSlpZ09e1ZFRiGEBAcHr1692sfHB/92ail9H7Oi2uPHjwkh3bt3V0gqx48f9/b2dnBw8PPzs7a2fu2116qrqwkhn3zyibe3t7u7u5eX19SpU2/evEmvnzdvnp+fn4eHx8yZM2trawkhlZWVr7/+urW1tZ+fn4ODg1gsTkpKIoTIZLLnn39eLBa7u7tnZ2efOHEiKCioc+fOf/75JyHk2LFj/fr1c3NzCwgI6NKlyzPPPFNTU9NsVSrcuHFjxIgRHTt2tLe379y588yZMxUWBmjUnj17+vfv36dPn9DQUFtbWz8/vzNnznAvkMvlmzdvdnV1dXFxGTNmjLOzs4WFxcsvv9zUDSMiIjw8PAYPHvzBBx8QQr766quAgAB3d3e2gmRSUlJQUJC7u/v8+fOPHj0aEhLSuXPnbt26ubi4/P7779xbZWRkjB071s7ObuLEic8++2zXrl09PDzu3bu3adOmZr8vAIAWkUqlv/zyy8KFC+3t7cVi8fz58xtNKiKRaPPmzUVFRUlJSX5+fkgqT0MOcjldz8fBwUHh/FtvvUUImTt3LvfksWPHjIyMJk+e/PjxY7lc/uOPPxJCZsyYQZ/dunUrIWTo0KEKt/r888/Zyfr6ehoRTp8+LZfLKysrhwwZ0qFDhz/++INeMHPmTEKIr69vUFDQG2+8YWFhkZmZmZGRYWpq+tZbbzU0NMjl8oKCAgcHh8rKSnWqUrZ582ZCyJQpUy5dunTv3r309PR//etfhJC+fftWVVWxy2xsbIyMjBS+EULIqlWr6uvr5XJ5aWnpqFGjjI2NT5w4wa555ZVXCCGffPIJvUYmk61bty4oKIg+e/36dUJIaGgou/7gwYN9+/a9d+8eO5OZmUkI8fPzUzjj6Oi4adOm48ePnzp16sUXXySEiMVids2DBw9sbGx69uyZl5dHzyxevJhW29T7oH341QPQaVVVVefPn4+JiRGLxao/XkUiUUxMTGpqquob4q+BOvAeyeWNhZUnT558//33pqamzs7O7JOP6t+/v4GBQU5ODjvj5eXFzlRVVdEuj8uXL3O/ytXVdffu3fT4p59+IoS89NJL7NkDBw4QQl588UX6kIaV48eP04efffZZTk7O+vXrCSHnz59nX7V3797a2lp1qlJGw8ratWu5J8eNG0cIWb9+PTujEFZo34qzszMNTFR2draBgYGrqys9efbsWUKIv78/986FhYXBwcH0WCGsnDp1ys3NLTc3l3t9U2GFe0Ymk9nZ2RFCWGKjb9H777/PrqENRb169Wr0TeAFwgqAzikqKlIzoKifURj8NVAHuoH+58GDB/379+/fv7+rq2vnzp3nzp0bHR2dnJzs4ODArsnNzb1586aDgwN3Tny/fv3kcvnly5cJIebm5rS/gzux6PTp0+Xl5eHh4fQh3WOCu4JIv379CCEpKSnceoyMjOjBkiVLnJ2dnzx5Qgj5/vvv2VTqWbNmmZqaqlOVmp5//nlCyPHjx5u64JdffqmtrR05ciR3ZG7v3r09PDxu375Nu71iY2MJIVOnTuV+oZ2d3caNG5VvePny5YULFx4/frxXr17q10kZGRk5OTkRQkpLS+kZunwk9+dlZ2dnaGiYl5fX/uafA0DbkclkEokkLi4uKirK3t6+e/fuw4cPX7VqlerxKLSvp6CgYOXKlV5eXmq+lhwrwqkBPWf/Y21tTZd2LS4unjZtmkwmmzZtmr29Pfea27dvE0IMDQ2/++47dpL+872srIw+nDdv3oYNG/bt27d+/fpu3boRQr766qtXXnmFBgt2k9TUVHaT8vJy7h0aNWPGjE8++WTHjh3nzp2bM2dOVFQU+1RWpyp1uLq6EkJycnKauiA9PZ0Q4ujoqHC+d+/eGRkZmZmZXl5eaWlp7FZcnp6eCmcyMjLGjRvn5+f31Ksh0czEftXpu839lsvLyxsaGqytrZXHRwMAMDKZLC8vLzk5OSUl5cyZM2rORhSLxdOmTQsKCsKY2baGN/d/TExMhg0bRo+XLl26du3auXPn3rx5kztVRyqVEkIaGhrY4FlCyODBgwcPHsxytJOT06RJkw4ePLhjx45ly5YVFRUlJiZmZWUp3KSwsJB7k2ansT3zzDMnT558++23L1y48O677y5btmzBggWffvqpsbGxOlWpgy4BR4cAN6qqqopdxtWpUydCSGVlJSGkoqKCnVHh/v37U6dONTc3P3z4cHx8/IwZM9SvsykTJ06MiYn5+eefly1bRtul4uPjCSGsTQsAgJJKpcXFxS1NJ4QQsVgcEBAQGhrq7++Pucdag7DSuA8++OCnn37KzMxctGjRrl272Hk6TVckEtFxpk1ZuHDhwYMHv/rqq3fffXfXrl1jx47ltkbQm7zwwgvjx49vUVVDhw49f/783bt39+zZs2HDhg0bNtjb27/zzjtqVtUsmjZUTDOmv5l0khQXnZREn7WwsGC3UiErK+vo0aOGhoZBQUHz588PCgrq2rVra4onhHh7e3/55ZeLFi0aOnToqFGjCgoK4uPjZ8+eTceyAIDeog0nGRkZ2dnZjW6SrFpwcPCIESOCgoK8vb0RUHiBsNI4U1PTHTt2jBgx4rvvvps6deqECRPo+d69exNCcnNzVX/5yJEjvb29//jjj4SEhB07drCNA9lNLl261OxNmuLi4hITExMaGurn53f06NF33nlHzaqaRbuTVDTGuLm5EULy8/MVztOXpl0/7u7uKSkpN2/eVB3FAgMDg4ODCSFz5szZuXPn22+/ze3Demo9e/YcMGDAp59+WlhYaG1t/fHHH/fs2bP1twUAHUJbTVg0OX36NHe7Y3WIRKLAwMCwsDBfX19HR0d08fCP3/G9AtHU1OU33niDECISiUpLS+mZhoYGOhT0//7v/1Tfk7bHiESi/v37KzxFs8vIkSOb+lo6GygpKYl7MiYm5saNG+xhQ0NDhw4dfH19W1QV0+hsINoXc+DAAXZGYTZQQUGBsbGxq6sr96vu379vaGjYs2dPmUwml8t//vlnQoi7uzudRK1MYTZQWVmZSCQihHAnP6szG0gul/v4+BBC2Iyny5cvm5ub79q1S803gRf41QPQoLq6upycnPPnz8fGxi5YsCAyMvLpPgpFIlFkZGRsbGxqaip3+QYtwF8DdeA9ksubDiuPHj2ig1gjIiLYye3bt9P/sw8fPlxTU1NfX19SUnLp0iWFr62tre3evTsh5KuvvlJ4SiqVuri4EELmzp2bk5PT0NBQU1Nz9+5d9qHbaFhZtWrVzJkza2pq6MNffvmFmzbUrIpRDis//vijoaFhcHAwd1qy8jory5YtI4Rs27aNPnz8+PH06dMJIT/88AM909DQMHr0aEJIcHBwSkqKTCZraGh4+PDhmTNn6J2V11nZv38/IcTJyYlNQn66sLJu3TpCSKdOnYYMGeLv7+/v7x8QEDB16tS1a9eWl5c39VZoGcIKwNOpqqrKyck5evRoK3MJFRwcvGDBgtjY2JycHC2nEwX4a6AOfX+P8vLyQkJCaKowNDT08PAYP378n3/+yS5ISEig/2d7eHh89NFH9OSXX35JV/igX2VlZTVv3jzlm69YsaJLly6N/hrk5uaOHTuWTlGhQ0GHDh2anJxcV1cXHR1NV5EXi8Vz58599OgR/ZKdO3daWlp27949JCRkxIgRFhYWb7/99pMnT9g91ayKSklJGT16tK2tbf/+/YcNG9anTx8zM7PXX39dKpXSCz7//PMxY8bQ2kaPHr1mzRp6vqGh4aOPPrK2th44cOCECRMcHBx69+69b98+7s2rq6sXLFhAe3YNDAwMDQ0tLCzmzp3b0NCwf//+5557jhBiZWW1ePFiev28efPoW/Hss8/Gx8e/9tprNIVYWFhMnDgxNjY2KSlpxIgR9Ex4eHhubm5ubm54eDh9iYCAANqkVF1dzRa9VdC/f3+2Jg2/EFYAVKOhhDaWxMTEREZGqrO6iWpisZg2nJw/f76p1af4gr8G6jCQY4b3U5HL5Xfu3Hn48KGVlVXfvn0bnRlbUVFx7949uoZKox4+fJidnS2Xy/v06aPO8NKGhob79+8/ePDAwsLCyclJeVaOOlUp3LCwsLCwsNDIyMjV1VXFLj8K6uvrs7KyKisru3fvTkfMKKurq7tz545UKrW3t7e3t2fLxrSdioqKSZMmTZ48mRtZCgoKoqOjr1+/fvr06YCAgLauoVlsiRr86oE+oyNeCSHJycmEkJSUlOLi4qcYXNKo4OBgT09PHx8fLy8vS0vLp14cQTsMDPBB3Dy8R9B+TJ8+/fbt28pTED/++OP333//yJEjYWFhvBTGhbAC+qO4uJhuvEqXX6KJJD09XYN7qgcHB9va2oaFhVlZWXl6etra2urcbB2EFXVghDO0HydOnBg1apTy+ZSUlE6dOtGuJQDQILpstEIcIYS0dG5ws+j0HFtbWx8fH93NJfDUEFag/QgICDh9+vRvv/02cuRIeubevXuffvrpkSNHvv76a1tbW37LA9AtrKeGZZG7d+/eunWLEKKp/hplNJQQQmg7qK+vLyFE4P04oAVofYL2o6KiYsWKFfHx8Q0NDTY2NiUlJXK5PCAgYMmSJUOHDuW7uv9CNxAIAe2gIYTk5+fTdZLKysro8JHi4uJTp061dQF0Lo+vr2/Xrl2dnJwcHBzMzc31818U6AZSB94jaIcqKyulUqmlpaUAW4kRVqDtsLYQQkhGRgbbdIymENIGvTMqiMViOr2AtpHQsa56m0hUQFhRB94jAK1CWIEW4eYP1h1DOD0ypC07ZVSjrSN0HAn5O44Q9NpAG8CYFQAA7WH9L4TTBUP+2f6hnY4Y1Vi7iLu7O13EknbWEEKw/DxoH/6HAwBoMW6DB/ln7CCcSTFEGMlDAVv7lQ4ZIZwggik2ek4qlZqamgowjAquIAAA7aDb3bGH3E4WKjExkftQmwM+ngJdcYRw+mUIp2sGKQTUkZCQMGvWrJiYmBdeeEFQ3XkYswKgVRizoinc/hSKdaNQ3I4Viq+xHU+NNYFw8wddZYSdRwTRaWlpaYcOHZoyZYqK7e61KS4ujq0ALhaLP/7445CQECE0tCCsAGiVnocVhd4TSiFSkH92o1A6lzOUcTfeYwNByD/DBybL6AmZTHby5Mlly5axxXzFYvF7770XHh7ObzLghhVGCA0tCCsAWqVzYUW5AYM0Fi+UmzFIu0gYytjIU4oN+2AP2TGaPaBREomkqS3VCCE5OTk8xoJGwwrFb0ML/207AKApdO1zBWy9DS7lpgvSTrNFo7iNHEQpcLDRphQyB2jW7t27VTy7YcOGjRs3aq0Y9aWmpo4fP57w1NCClhUArWItKzk5OdzzyqM7qUZThQAnmGgNG0bKKEQNbq8KhbQBwiGTyTp06KD6mqqqKr7+j1XRsqJAyw0taFkBUJdyu4Vyx4fC/BHSdHOFinbg9keh64RS3gSbTV1hsKQHtDMnT55s9pqEhISoqCgtFNMa2m5okWtC25YIAAAAAiYWi48ePaqRRNF4zNDMXQAAAEAvicXi2NjYqqoqjSSKRmHMCmiVwjJc3LGfCtNJ0tPT2aS+9oEOtmALi9ExnspdIURpgCcjqDWaAOAppKWlicVi1decP3/ez89PO/UoUH/MCrVgwYKXX35ZC4vEIKzA0+Mmj6Z2OSG6P8dEYeYIaSxhcCesUk0FC52bugwAmjVgwAAV/xITiUQFBQXarIdLzbBCV4WZNGmS1gYCY+Qa/AN3UQ0WOLjhQ7caPEQiUWBgIPdMszNHMKITANrUe++9pyIQrF+/XpvFtJTWmlIU4I+yXuAuG8piB5sTK/B5sAoNGwqtGgrzRxA1AEDgwsPDU1JSNm3apPzUggULJk2apP2SmqX9phQF6AbSeawvhnXE3L1799atW0RgrSAKk1e5mUNhiEb7DhzoBgIAQohUKk1ISFi3bl1qaqpIJFq/fj2PUYBR7gbiqylFAcKK0LFGETYWla7kwW9zCLd7pakt1ggGhDYGYQUAuCQSiXD+VLKwwntTioJ2++9X3UJXG6NNI2yAiJbHpXLzB3dgBxs6ii3WAAA0TjhJhRJIU4oCtKxoD+2vUUgkbCJr22HLk7ONXrntH+27z0WA0LICANBS+JRqExKJhG71QkNJ240dYUGEtYWwAadIIQAA0D7gw6y1iouLCwsL09LS6LBWzfbdsK4ZlkVopww2ZgMAAP2BsNIyEomE9uMkJiZqqr2Eto6wPhoaR9AuAgAAQOHjUBU6yiQ5OTklJSUjI6OVs2+4y6sjkQAAAKgJn5T/QOcJ03Syf//+p+vQoQuK0I4bGkqENtgbAABAhyCsEKlU+scff/z6668HDhxoabcOHVPCcgkm9wIAAGicnoYVFlC2bdumfvMJiyZ9+vTx9PREJw4AAIAW6NdnrUQiSUxM3LFjh5otKGKxOCAgwMfHx8vLq0+fPpiAAwAAoH16EVbS0tIOHTqkTiMKbTsJCwvz9fVFwwkAAOi0a9euFRUVKZwcPHhwt27duGfOnTsnlUrZQ2tra7aJikC05w9jiUSye/fuZjOKWCyeNm3a4MGDhwwZghEnAKCO3NzcpKQkeuzr68vdEov55ptv6MHgwYO9vb0bvc/hw4fpZ4mhoeGcOXM0UptMJvvuu+/o8dChQ8VisUZuC09t6dKl69ata+rZixcvDhs2rLy83NraWuGpQYMGXb16tTUvLZFIjh49mpCQUFpaSgiZNm2ah4cHd09ZKisrKyUl5dixY+Xl5VOnTg0NDRVaWGmHy+3LZLKTJ08uW7ZMRV+PSCQKDw8PDw/39vZG5w5ok/4st5+VlXXo0CHV18ycObN3797aqUezKisrr1y5snXr1gMHDmzevHnevHnK1yQnJ2/fvn337t1r165dvnx5o/fJysq6efNmdHR0bW2tTCbTSG1yuTw5OXnbtm2xsbEff/zx0qVLm7ryr7/+WrduXVRUlJ+fn0ZeGhpVVlZ27dq1y5cvL1++nP3i29nZbdiwwdXV1cvLy8TERC6Xp6WlZWVlvfvuuxKJZObMmTNnzvT29tbIL8j69euXLFlCCDlx4kRISEij1zQ0NPTp02fKlCkbNmxo/StqnrwdqaqqiomJUfHNisXizZs3FxUV8V0p6K92+avXqPLy8hMnTrz66quEEHNz8zf/9vrrr7/00ktTp041Nzc/duwY32W2ytq1awkhmzdvbuqCzZs3E0LWrl2r+j42NjZGRkaarY1+5Hz88ccqrpk/fz4hZODAgZp9aWjKK6+8wv1I+vHHHxUu2LFjByFkxIgRdXV1GnzdsrKyTp06EUImTZrU1DVHjhwxMDDIysrS4OtqUDvpBpJKpevXr1+1alWjzwptq2sAfdClS5eQkJCysrKvv/7ayspqy5YtChewXb6BL9OnTz9z5szcuXP5LkRffPbZZ0ePHr1//z59uGDBguDgYBsbG/rwypUr8+bN69GjR3x8vGZHTFpbW0dFRX3zzTeJiYl5eXmOjo7K12zbtm306NGurq4afF0NMuS7gNaSyWRxcXEuLi7KSUUkEsXExBQVFd24cSMqKgpJBUBQBPtnUX2sU08jl2nfyJEjU1NT//Wvf2nqhprqyWqvunTpsnXrVvawqKho0aJF9Li4uHjatGlyufynn36ys7PT+EvTVrT6+vqvv/5a+VmJRHL8+PE333xT46+rKbodVoqLi8eOHTtr1iyFIbRisfj8+fP37t1buXIlxswCCNMHH3wwbNgwhZNlZWWFhYXNfubJ5fJHjx61soCampra2tpmL3v48KHCS5eWlpaUlMjl8g4dOqjzQvSyurq6wsLCurq6FhXZ7BtC67l//z53Noem1NbW0oGZjZJKpXl5efR1T58+7e/vHxsbq/Ea2plJkybNmDGDPdy7d+8vv/xSX18fERFx7969L7744rnnnmuL1xWLxcOHDyeEfPPNN8r/E27fvr1nz550NxiB4rUTqlXOnz8vEokUvp3IyMjU1FS+SwNoUjv41WuRH374gRDi4OCg+rLHjx9/8MEH9vb2zs7O7u7u5ubm06dPz8nJoc/+/PPPgYGBbm5ub731VklJybJly+zs7MLCwiZOnOju7u7m5jZs2LB58+Y1euczZ85MmTLFy8tr2LBhdHBJbm7uoEGDunTp4uLi0qNHj549e27ZsoVenJmZSe/p5+f35MmTbdu2eXp62tnZ0Wdra2uXLl3avXt3Gxsbd3f33r17W1lZETXGrERFRQ0fPtzIyIgQYmZmFh4efv/+fe5lymNWVL8hVHl5+cKFC21tbZ2dnd3c3MzMzGxsbL7++mv6rMKYlezs7ODgYDc3t5EjR8bFxcnl8m3btvn7+7u5uUVFRdFrTp48OWrUKDc3t3nz5iUmJo4ePZrGrGeeeebq1avcl05ISPD29ra1tR0yZIiNjQ2dB7t06dKm3gfgKiws7Nq1K/tT0LNnT9q49dJLL7Xp6+7bt4++4v79+7nnHz9+3L17d9XDm3inq38x6Z8ALrFYjJgCwoewIpfLk5OTv/zyS+6ZCRMmmJiYsPG26enpPXr0sLOzYx/qmZmZhBAnJ6fBgwdHRUWNHj165syZcrk8ICCAEHLkyBHu3WbPnn3gwAHuGS8vr8TERHqclpbm5uZG7yyTycaMGUMI+b//+z92sZ2dnbGxcUBAwOTJk1944QUWVui/O9evX19fX0/PqDnAdsqUKZcuXbp37156ejr9WOrbt29VVRW7TDmsNPuGSKXSAQMGdOrUKSkpiZ6prKycOnUqG8yrPMB20aJFYWFhjx8/Zmfou+rn56dwxtHRcdOmTcePHz916tSLL75I/8Cya06ePGloaDhu3LiamhpayYgRIwghp0+fbup9AAVsbjkzaNAg+n62nbq6uh49ehBCAgMDuefj4uJMTU0FPvVEJ/9iKk/5UfHHAkBQEFbkcvm6detWrVrFHiYmJhJCoqOjudfQv+avvPIKfUg/RIcNG0YflpaWrlixQi6X79y5kxASERHBvvDWrVsKf45v3bplY2Pz5MkT+jA3N3fHjh3sWdqFv3r1anaGjhiora2lD9988025XJ6QkEAICQkJ4Rb5dLOBxo0bR0MPO6MQVtR5Q1avXk0I4b6Ncrl83759TYWVNWvWjB07ln1TVFNhhXtGJpPRN6SyspKemTBhAiHk5MmT7Br6U37hhReaeh9AmcIUYoV43UbYp2dGRgY7OWLEiNmzZ2vh1VtD98asyGQy7lhakUh0/vz5Rhc5AACByM/PN+ZQWPnj4MGDhBB/f3/uSfqJTp9iaE8KIaRr165r1qwhhEyfPr1jx46HDx9mIza+//57QsiZM2f++usvemb//v3h4eFsfEmvXr1efvlldk9LS0uiNDCF+1p0HlN8fDwhZOrUqU/1BvzD888/Twg5fvx4Uxeo84bExcUp1zN+/PjZs2cr33Dr1q3nz58/dOiQqalpS6s1MjJycnIihLDBKxKJhBDi4ODArqH/XmdvOKhj+/bt3Gkfy5cvf/z4cVu/6GuvvWZiYkII+eqrr+iZ9PT0c+fOCXloLaV7YYUGf4p2/WA5IwCB69GjRzkHbRVg0tPTCSEK0yltbW3Nzc1LS0uVFwvnsrS0nDx5cnV19c8//0wIaWhoiI2NnTx5slwu37t3L70mPj4+KipK4Qvv3Llz7ty5o0ePXrlyRZ1vIS0tjRDi5uamzsWq0WlQOTk5TV3Q7Bvy+PHj27dvE6UZVebm5jRYcP3www/z588fM2bMUyQVis5mkv/dLkhHqJSVlbELaI5RXoAVVHB2dh40aBB7mJmZ+eGHH7b1i9rZ2U2bNo0Q8v3331dXVxNCtm3bNmjQoGbXqy0rK7t69aryLyMdNs6wYe+PHz9mJ+kLtZLuhZWzZ8+y4/feew+TfQCEz8DAwIJj+PDhdIkqqqqqihBiZmam8FX0msrKStU3p20JdB7K6dOnHR0dae/Mnj17CCFZWVkVFRXcf9IcOHDA0dExNDR0165dycnJarYH0L/CnTt3Vudi1eh3qmIiUrNvCH1PDAwMlK9RcOrUqQ8//NDY2HjFihW0RaT1Jk+eTAg5cOAAO/PTTz8RQsLDwzVyfz3x8ccf//bbb9z1VNatW6fmKGkznAAAETFJREFUJrutQTsiHj16FBcXJ5VK9+zZo06zyooVK4YMGcImWjPl5eXffPONn5+fvb39v//9b7Y5QH5+/sKFC93c3DZs2ECDdSvp3qJwtOeY8vX15bESAHg6o0aNGjVqFHtIG8OV28BramrYsyqEhISIRKKkpKSSkpLdu3dHR0f3799/4MCB165du3LlyvHjxyMjI9lKJxKJJCIiwt3d/dq1a7Rj6Mcff6SftarRxnONNNTTqEFnEjWq2TfEwsKCECKXy6VSqer35/bt28nJyV9//fXatWtfffXVkydPtr7+N998848//vjiiy/u3Lnj6el5/fr1lJSUjz/+OCIiovU31xOnTp1avny5i4vL999/HxgY+OTJE0JIXV3d3LlzL126xLog24Kvry/97di2bVtDQ4OxsXGzPziZTPbrr78OGzbs559/fvToUZcuXdhTtra2y5cv/+OPP7Kzs1etWsX2R2xoaMjMzExKSho6dKhGytaxlhWZTHbq1Cn20NnZmb9aAEAzaN9Kfn4+9+TDhw+rqqq6dOnS7AJZRkZGUVFRMpls165dR48epf++p3NYdu/evX//fm4f0G+//SaTyUJCQtRcIoXp1asXIeTu3bst+qpG0X9oenl5NXVBs2+ImZkZ7e65efOm6tf617/+5ejouHz5cg8Pj6SkJOVJKE/ByMioe/fur7zyyoIFCwYOHLhy5cq//vpLxQ5EoCA3NzciIqJjx46HDh3y9fX94IMP2FNXr17VwtY8tHHl2rVrK1eunDNnTseOHVVff/z4cX9//zlz5tTU1Ozfv7/Z+9++fXvq1Km7du3SVFIhOhdWuANWIiMjeawEADRl4sSJhJALFy5wT9I9jcePH6/O8q+0J2jVqlWjRo2iLRZRUVEmJia7du0yMDDgxgJ6t5auzEb+3hxAnTaYZtHJPtOnT2/qAnXekClTphBCGl2NVJmJick333xjYGDw9ttvP3jwoBW1E0LItm3b1q1b9/7774eEhERERIwYMUJFKxEoqK2tnTZtWmlp6c6dO/v3708IWbZsGfd/0ZUrV/75559tWkNkZCRd47+oqOiNN95o9vq9e/dGRkbOmDHD1NS02byblZU1Y8aMPXv2cEfktJ6OhRXugBVBr7UHAGqbOnXq8OHDY2Njf//9d3rmwYMHK1assLS0VBiK2xRvb28vL6+ampro6Gh6xsbGZvz48VKpVGFo7bPPPksI2b9//5UrVwoLC8+cOUOn3Tbr1Vdf7dat2+HDh2NiYh49etTQ0CCRSOio2xbZt2/fgQMHgoODadpolDpvyLJly3r06LFz586FCxdmZ2fL5fL6+vqCgoKmxgv7+vq+8cYbDx8+bP28jyNHjhBChgwZMnz48ICAgICAgFGjRs2aNWvnzp319fWtvHm798Ybb/z+++9LlixhQ3w6dOjw7bffsq6fmpoahf0ONc7MzIxuCDV27Ng+ffqovriqquratWsjR460srKaMGFCcnLynTt3mro4MzNz1KhR33333YABAzRcNL8zp1uK25qisJgjgE7Q0V+9p5CXlxcSEtK9e3dCiKGhoZubW0hIyC+//NLoxY8ePYqOjjY3Nw8ICBgzZoylpaWvr+/169fps4cPH6YrhVtYWEycOPGHH35QvsOnn37avXt37l61CQkJBgYGEolE4cp33nmH/RT8/f3pQNEePXq89dZbt27dmjJlCh3zGBQUpLCKyfXr19mfYENDw/79+9N/lfbt2/fTTz9t9PtKSUkZPXq0ra1t//79hw0b1qdPHzMzs9dff10qldILPv/88zFjxtAPqtGjR69Zs0adN4TKycmZOHEi/Vr6XwcHB7oa7+rVq5955hlCSJ8+fb777ju5XF5SUsLGCY0dO/bGjRuvvfYanQNC39XY2NikpCS6vJuFhUV4eHhubm5ubm54eDgdFhMQEECXzsvOzm7qH81sGRhoFN0YaNSoUTKZTOGpxYsXc99J7lJAbUEikRgaGh49erTZK7/77rvFixfTYzpmdPny5QrX0BlGZ86csbe3J4TQpYk0S8f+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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The latching current of an SCR is",
     "options": [
      "Equal to the holding current",
      "Greater than the holding current",
      "Less than the holding current",
      "Zero"
     ],
     "answer": 1,
     "explanation": "Latching current: the minimum anode current needed to keep the SCR on immediately after turn-on, when the gate signal is removed.<br>Holding current: the minimum anode current below which a conducting SCR turns off. The latching current is 2 to 3 times the holding current."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An SCR with a latching current of 20 mA is connected to a 100 V DC source through a pure inductance of 0.1 H. The minimum width of the gate pulse required to turn it on is",
     "options": [
      "2 μs",
      "200 μs",
      "50 μs",
      "20 μs"
     ],
     "answer": 3,
     "explanation": "With a pure inductive load, V = L di/dt, so the current rises linearly: i = (V/L) t. The gate pulse must last until the current reaches the latching current.<br>t = I<sub>L</sub> × L/V = (20 × 10<sup>−3</sup> × 0.1)/100 = 2 × 10<sup>−5</sup> s = 20 μs."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the two-transistor model of an SCR, the device turns on when",
     "options": [
      "The sum of the current gains α<sub>1</sub> + α<sub>2</sub> approaches zero",
      "α<sub>1</sub> equals α<sub>2</sub>",
      "The sum of the current gains α<sub>1</sub> + α<sub>2</sub> approaches unity",
      "The gate current becomes negative"
     ],
     "answer": 2,
     "explanation": "Anode current I<sub>A</sub> = (α<sub>2</sub>I<sub>G</sub> + I<sub>CBO1</sub> + I<sub>CBO2</sub>)/(1 − (α<sub>1</sub> + α<sub>2</sub>)).<br>The current gains increase with emitter current. A gate current raises the currents, and when α<sub>1</sub> + α<sub>2</sub> → 1 the denominator tends to zero.<br>The anode current then rises regeneratively and is limited only by the external circuit."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An RC snubber circuit is connected across an SCR to",
     "options": [
      "Protect it against a high dv/dt",
      "Protect it against a high di/dt",
      "Increase its current rating",
      "Reduce its on-state voltage drop"
     ],
     "answer": 0,
     "explanation": "A high rate of rise of forward voltage produces a charging current through the junction capacitance, which can turn the SCR on falsely.<br>The capacitor of the snubber limits the dv/dt across the device; the series resistor limits the capacitor discharge current when the SCR turns on.<br>(Protection against di/dt is given by a small inductor in series with the SCR.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The turn-on delay time of an SCR is reduced by",
     "options": [
      "A lower gate current and a lower forward voltage",
      "A higher gate current and a higher forward voltage",
      "A lower gate current and a higher forward voltage",
      "Reducing the load current"
     ],
     "answer": 1,
     "explanation": "Turn-on time t<sub>on</sub> = delay time + rise time + spread time.<br>The delay time is the time for the anode current to reach 10% of its final value. A larger gate current injects charge faster, and a higher forward blocking voltage narrows the effective base, so both reduce the delay time."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For reliable commutation of an SCR, the circuit turn-off time must be",
     "options": [
      "Equal to zero",
      "Less than the device turn-off time",
      "Equal to the turn-on time",
      "Greater than the device turn-off time"
     ],
     "answer": 3,
     "explanation": "The device turn-off time t<sub>q</sub> is the minimum time for which the SCR must be reverse biased, after its current falls to zero, to regain forward blocking capability.<br>The circuit turn-off time t<sub>c</sub> is the time for which the commutation circuit keeps it reverse biased.<br>If t<sub>c</sub> is less than t<sub>q</sub>, the SCR turns on again when forward voltage is reapplied: commutation failure."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Five SCRs, each rated at 1000 V, are connected in series to withstand a string voltage of 4000 V. The string efficiency is",
     "options": [
      "125%",
      "20%",
      "80%",
      "100%"
     ],
     "answer": 2,
     "explanation": "String efficiency = string voltage/(number of SCRs × rating of one SCR).<br>String efficiency = 4000/(5 × 1000) = 0.8 = 80%.<br>Derating factor = 1 − string efficiency = 20%. Equalising resistors and capacitors are used to share the voltage equally."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A TRIAC is equivalent to two SCRs connected in",
     "options": [
      "Inverse parallel",
      "Series",
      "Parallel in the same direction",
      "Inverse series"
     ],
     "answer": 0,
     "explanation": "A TRIAC conducts in both directions and is triggered by a gate pulse of either polarity. It is equivalent to two SCRs in anti-parallel with a common gate.<br>It is used for AC power control at low power: lamp dimmers, fan regulators and heater controls."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A GTO thyristor carrying an anode current of 600 A has a turn-off gain of 4. The negative gate current required to turn it off is",
     "options": [
      "2400 A",
      "150 A",
      "600 A",
      "37.5 A"
     ],
     "answer": 1,
     "explanation": "A GTO is turned on by a positive gate pulse and turned off by a negative gate pulse; no commutation circuit is needed.<br>Turn-off gain = anode current/negative gate current.<br>I<sub>G</sub> = 600/4 = 150 A.<br>The low turn-off gain (3 to 5) is the main drawback of the GTO."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A power MOSFET is a",
     "options": [
      "Current-controlled, minority-carrier device",
      "Voltage-controlled, minority-carrier device",
      "Current-controlled, majority-carrier device",
      "Voltage-controlled, majority-carrier device"
     ],
     "answer": 3,
     "explanation": "The MOSFET is controlled by the gate-source voltage and draws negligible gate current. Conduction is by majority carriers only, so there is no stored charge and it is the fastest of the power devices (switching in tens of nanoseconds).<br>Its on-resistance has a positive temperature coefficient, which makes paralleling easy."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A power MOSFET with an on-state resistance R<sub>DS(on)</sub> of 0.2 Ω carries a steady drain current of 10 A. Its conduction loss is",
     "options": [
      "2 W",
      "10 W",
      "20 W",
      "50 W"
     ],
     "answer": 2,
     "explanation": "In the on-state a MOSFET behaves as a resistance R<sub>DS(on)</sub>.<br>Conduction loss = I<sub>D</sub><sup>2</sup> R<sub>DS(on)</sub> = 10<sup>2</sup> × 0.2 = 20 W."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An IGBT combines the",
     "options": [
      "High input impedance of a MOSFET with the low on-state drop of a BJT",
      "Gate turn-off capability of a GTO with the bidirectional conduction of a TRIAC",
      "Low input impedance of a BJT with the high on-state drop of a MOSFET",
      "Latching action of an SCR with the speed of a diode"
     ],
     "answer": 0,
     "explanation": "The IGBT has an insulated MOS gate, so it is voltage-controlled with a simple gate drive.<br>Its output is that of a bipolar transistor, with conductivity modulation, giving a low on-state voltage drop at high voltage ratings.<br>It is slower than a MOSFET (tail current at turn-off) but faster than a BJT, and is the standard device for inverters and drives."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Consider the following statements :<br>1. The power MOSFET is a majority-carrier device.<br>2. The IGBT is a minority-carrier device.<br>3. The thyristor is a majority-carrier device.<br>Which of the statements given above are correct?",
     "options": [
      "1 only",
      "1 and 2 only",
      "2 and 3 only",
      "1, 2 and 3"
     ],
     "answer": 1,
     "explanation": "Statement 1 is correct: in a MOSFET the current is carried by majority carriers only.<br>Statement 2 is correct: in an IGBT minority carriers are injected into the drift region (conductivity modulation).<br>Statement 3 is wrong: the thyristor, like the power diode, BJT and GTO, is a minority-carrier (bipolar) device."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase half-wave diode rectifier feeds a resistive load from a 230 V RMS supply. The average output voltage is approximately",
     "options": [
      "207 V",
      "146 V",
      "230 V",
      "103.5 V"
     ],
     "answer": 3,
     "explanation": "V<sub>m</sub> = √2 × 230 = 325.3 V.<br>For a half-wave rectifier, V<sub>dc</sub> = V<sub>m</sub>/π = 325.3/3.1416 = 103.5 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase diode bridge rectifier feeds a resistive load from a 230 V RMS supply. The average output voltage is approximately",
     "options": [
      "103.5 V",
      "230 V",
      "207 V",
      "325 V"
     ],
     "answer": 2,
     "explanation": "V<sub>m</sub> = √2 × 230 = 325.3 V.<br>For a full-wave bridge rectifier, V<sub>dc</sub> = 2V<sub>m</sub>/π = (2 × 325.3)/3.1416 = 207 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A three-phase diode bridge rectifier is fed from a 400 V (line), 50 Hz supply. The average output voltage is approximately",
     "options": [
      "540 V",
      "468 V",
      "566 V",
      "270 V"
     ],
     "answer": 0,
     "explanation": "For a three-phase bridge (six-pulse) rectifier, V<sub>dc</sub> = 3√2 V<sub>L</sub>/π = 1.35 V<sub>L</sub>.<br>V<sub>dc</sub> = 1.35 × 400 = 540 V.<br>(The peak output voltage is √2 V<sub>L</sub> = 566 V.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The frequency of the output voltage ripple of a three-phase bridge rectifier fed from a 50 Hz supply is",
     "options": [
      "150 Hz",
      "300 Hz",
      "100 Hz",
      "600 Hz"
     ],
     "answer": 1,
     "explanation": "A three-phase bridge rectifier is a six-pulse converter: its output has six pulses for every cycle of the supply.<br>Ripple frequency = 6f = 6 × 50 = 300 Hz.<br>(A three-phase half-wave rectifier is a three-pulse converter with a ripple frequency of 150 Hz.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the single-phase half-wave controlled rectifier shown in the figure, the thyristor T is fired at a delay angle of 60°. The average load current is approximately",
     "options": [
      "15.5 A",
      "10.35 A",
      "5.18 A",
      "7.76 A"
     ],
     "answer": 3,
     "explanation": "V<sub>m</sub> = √2 × 230 = 325.3 V.<br>For a half-wave controlled rectifier with a resistive load: V<sub>dc</sub> = (V<sub>m</sub>/2π)(1 + cos α). V<sub>dc</sub> = (325.3/6.283) × (1 + cos 60°) = 51.77 × 1.5 = 77.6 V.<br>I<sub>dc</sub> = V<sub>dc</sub>/R = 77.6/10 = 7.76 A.",
     "figures": [
      "data:image/png;base64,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YikoKPjss8/Onj1bXV3dpUuX8PDwqKioESNGGAyG4OBgTxUGn0Rgao94JAfAYxITE9PT0+X26NGjPfXS3ObNmwcNGnT//fd/9913w4cPv//++xMSEiwWy/r16xMSEgYNGuSRqgB4FXqYAHiYZ1dNefLJJ9esWZOYmPi///u/PXr0aPLp22+//eSTT8rJNgGt0MPUHhGYAHiYxWIZOXJkUVGRECI1NXXNmjVuO/U777wze/bsyMjIb775JiIiovkBdXV1gwYNqqiocFtJ6AgITO0Rj+QAeJhOp8vLy5MvzWVlZa1du9Y957VarfIFvaVLl7aYloQQgYGBL7/8snvqAeDN6GEC4BXcv2pKSUnJ0KFDhRCFhYXDhw939ekABT1M7RE9TAC8gu2qKWPHjvVzmuoZDx06JITQ6XRDhgxx7bUBaP8ITAC8hbJqinvIodzh4eEBAQFuOymAdorABMCLZGZm5ubmuudcZrNZCMEcSwAc4dbXdwHAPp1ON2XKFPcM7Ojatav4d2xq7uGHHz558qRSyYgRI7KystxQFQDvRGAC0EHJhVmuXLly9erVsLCwJp9u2rTp8uXLsbGxFy5c2LJly5w5czxRIwBvwSM5AB3U+PHj/f39rVbr559/3uIBERER/v7+4t99UQA6MgITgA6qe/fus2fPFkK8/vrrnq4FgLcjMAHouJ5//nm9Xv/222/v37/f07UA8GoEJgAdV1RU1AcffDBgwIAZM2Zs2LDBYrHYfnr06NEff/zRU7UB8CrM9A2go6uurl6/fv3mzZvPnj07YsSIsLCwc+fOfffddxaLZcKECRMnTvzFL37R2topQBsw03d7RGACgH+5fPlyZWXltWvXgoODe/Xq1bNnT09XBN9EYGqPCEwAALgVgak9YgwTAACACgITAACACgITAACACgITAACACgITAACACgITAACACgITAACACgITAACACgITAACACgITAACACgITAACACp2nCwAAwHco68RpdTDrzXkJepgAAABU0MMEAIDGNOkWuqHOKrgaPUwAAAAqCEwAAAAqvO6RnMViOXPmTElJyXfffXfgwAHbj1JSUuTG4MGDY2Ji4uLiBg4cGBoa6okyAQBAB+LnJcPvTSbTO++8s2vXrry8vBv6osFg+PnPf3733XcnJCTodF6X/wAAHYoceKThGCYvuU3Dw4HJbDa/9tprf/vb34qKiuwcptfre/ToYf8YIUR6evrPfvazuLg4TWsEAMBRBCZf5bHAZDabMzMzV6xY0WS/wWBYuHDhwIEDhwwZ0qdPnxY7jcrLy6urq4uLi3fv3v3WW281b2HdunWJiYmuKh0AgFYQmHyVBwJTi1EpOTl5yZIl8fHxbRiTVFxcvGPHjpdfftloNCo7DQbDli1b6G0CALgTgclXuTswZWdnp6WlKclGr9dnZmZOnz5dk7HbBQUFixcvtn1yl5qaunr1agaGAwDcg8Dkq9wXmMxm84wZM5Qx3TIqPfDAA5qP1C4uLn7qqadsT5STk8MTOgCAGxCYfJWb5mEqLi6OiYlRQkx6enpFRUVKSoor3muLi4vbv39/bm6uXq8XQhiNxrFjx2ZkZFgsFs3PBQAAOgJ39DBlZ2fPmTNHbuv1+s8++6x///6uPqkQwmKxpKWlZWVlyR+TkpLef/99ph4AALgOPUy+yuWBKSMjQxnfnZyc/MYbb7g5suzZs2fq1KlyOykpaefOnZoMabJaraWlpYWFheXl5ZcvXw4KCho4cGBSUlKvXr1sD6uurj506NCJEycuXLhQU1MTHh4eFxd39913BwUFNW/z6NGj7733ntFo7Nmz5/Tp00eMGGGngP3791dWVtruCQ0NnTVrlu2eI0eOfPXVV8qPkZGRyn8KAIAreENgqqys3L9/f/PWgoODIyMjhw0b1qNHD+fLu9GStm/fnpqa2uKn1dXVOTk5hYWFQoj4+PhZs2Z16dLF8cbLysoOHTp0+vTpqqqqwMDAiIiIYcOGjRo16qabbtKmeiGEqx/J2aal9PT07Oxs93fwTJky5YcffpCP5/Ly8mJiYsxms/PNVlZWxsbGLly4sLCwUKfTGY3GZ555pm/fvr/97W9t/+dOT09PSkrasGGDyWQKCAg4fPjwfffdFx0dvXfv3iYNPvnkkwkJCVVVVQkJCadPnx45cuSyZcvsFBAYGFhRUfH0008vWLDgt7/9bWVlZfMQFhQUVFVVtXHjxiVLlpw6dSowMND5CwcAeLnAwMC6urp//vOfCxYsWLBgwSuvvLJly5bXX3991apVkydP1uv1EyZM+PLLL91TzPXr19PT02NjY1evXt3iAceOHRs2bNiaNWsGDx7cv3//jIyMuLi448ePO9L4vn37EhISYmJi1q1bd/ny5e7duwcFBRUXFz/00EN6vX7RokWXLl3S7EqsLpOenq6cJT8/33UncoSSmYQQSUlJ9fX1TjZYUVHRqVOnixcvKnuuXLly6623CiFeeOEFZWdaWtr8+fNtv5iTkyOECAkJqaysVHbK54Zr1qxR9jz11FNCiPXr19svY+XKlUKIgICAc+fOtXbMHXfcsXDhQscvDQDQZhreW51sSolExcXFys4rV648/PDDQoguXbqUlpZqUWarGhsb33zzzT59+txyyy1CiJ49ezY/5tq1a/369evXr191dbXcc+bMmbCwsIEDB16/ft1++88995wQok+fPp9//nmTj2pra3//+98LIaKiosrKyjS5HFcFpvz8fO9JS5K2mamiomLIkCFNdsrcEx0drexJS0t79dVXmxzWt29fIcRf//pX+WNNTU2PHj26dOlSU1OjHGMymfz9/fV6fW1trZ0yzp07FxAQIIT4wx/+0OIB8hfmyy+/dPjKAABt5+WByWq11tXVybvh0qVLna7Rnuzs7BUrVpw8efLw4cOtBaaXXnpJCLFq1SrbnfLJXVZWlp3GP/zwQyGEn5/f4cOHWzvmoYceEkIMHz68oaGhzVehcElgOnXqlJKWtm7d6opTtI1tZkpPT3emKYvFcv78+SY79+zZIxuvq6uTey5duvTjjz82OUzOcbBy5Ur5o3w8N2HChCaHyTFM+/bts1/J7NmzhRB9+/a1WCzNP33sscfGjBnj4EUBAJzk/YHJarXef//9Qojx48c7VZ/D7ASmO+64Qwjx8ccf2+587733hBD2b1533XWXEOLuu++2c0xJSYn8L7Bjx462VW5L+xFFFotl9OjRSihJSUnR/BRtFhkZWVRUJAe7rVix4u67727z/Ez+/v7NB83V1dUJIYKDg2WvjxAiIiKi+XcvXrwohFBeFfz000+FEDExMU0OGzp06NGjR//5z39OnDjRTiW/+tWv3n777YqKitzcXPk7oLh69Wp2dvYrr7zi8GUBAHyfHPMaHBxs/7AdO3Y0ebuoibCwsHnz5rW5jNraWpmlmtwBhw4dKoQ4ePBgXV1di6Nvr1+/Lm+d48aNs9P+bbfdFhkZaTKZ9u7dO2PGjDbXKWkfmObNmycn8k5KSnr22Wc1b99JkZGRubm58mWxmTNnlpaWajgP+Pfffy+EsP9224kTJ7799ttu3brdd999cs+3334rC2typOwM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qm/fvq0defXq1W+//Van08XGxoaEhDh/agCAF5Id/JrcWzVsCs5zVWASXpaZsrOz58yZI7fT09OfffZZT1UCAPBhBCZfpf0YJkVkZGROTo58aU5Oge2pMeAZGRmkJQAA0GYu7GGSbPuZ9Hp9Tk5OYmKiS89oy2w2z5gxIy8vT/5IWgIAuBQ9TL7KhT1MUmRkZFFRkRwDbjQax44d+8QTT7jn1bk9e/bExMQoaSk/P5+0BAAA2sDlgUkIERkZ+cUXX8i5BoQQWVlZffv2del6cyaTaeLEiVOnTlV6tk6dOuXOni0AAOBL3BGYhBA6nW7NmjW5ublySJPRaJw6derw4cM1nw28vLw8JSWlR48eSsdSampqRUVF//79tT0RAADoOFw+hqkJs9m8fPly20VFDAbD008/PX36dGdWwLVYLAcPHvzrX/8qJ6VUWt6yZUtcXJxTFQMA4DDGMPkqdwcmqby8fPny5bbhRgiRlJS0YMGCMWPGON4bZDabCwsLP/zww5dfflk+fZP0en1mZuYDDzzg8cmfAAAdCoHJV3kmMEktxiYpOTl58ODBMTEx0dHRUVFRyv7q6uri4uJLly4dOHDg+PHjRUVFTb4o+6uISgAAjyAw+SpPBibJbDbv2rXr+eefb55+HKfX6x9//PGf/exnPIADAHgQgclXeT4wKeTztW3btn388ccOhqfk5ORp06bd0FM8AABch8Dkq7woMDVhMpnMZnNJScmVK1fkPN1bt24VQowZM0YI0adPHx66AQC8DYHJV3lvYLLF/zQAgHaBwOSr3DQPEwAAQPvFUy0AADQmO4fgS+hhAgAAUEFgAgAAUMEjOQAANOPIGG3lgR0DutsRepgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABUEJgAAABU6DxdwA3w8/PzdAkAAKAjah89TFar1dMlAACgJW5t7Ysff2AAAAD2tY8eJgAAAA8iMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKggMAEAAKj4PxLui7z0sZ8PAAAAAElFTkSuQmCC"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase fully controlled bridge converter is fed from a 230 V RMS supply and operates with continuous load current at a firing angle of 60°. The average output voltage is approximately",
     "options": [
      "179 V",
      "207 V",
      "103.5 V",
      "155 V"
     ],
     "answer": 2,
     "explanation": "For a single-phase full converter with continuous conduction: V<sub>dc</sub> = (2V<sub>m</sub>/π) cos α. 2V<sub>m</sub>/π = (2 × 325.3)/3.1416 = 207 V.<br>V<sub>dc</sub> = 207 × cos 60° = 207 × 0.5 = 103.5 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase full converter with a highly inductive load operates in the inverting mode when the firing angle is",
     "options": [
      "Greater than 90°",
      "Less than 90°",
      "Equal to 0°",
      "Equal to 45°"
     ],
     "answer": 0,
     "explanation": "V<sub>dc</sub> = (2V<sub>m</sub>/π) cos α is positive for α &lt; 90° (rectification) and negative for α &gt; 90°. The current direction cannot reverse, so a negative average voltage means power flows from the DC side (which must contain an EMF source) to the AC supply:<br>line-commutated inversion.<br>The full converter is therefore a two-quadrant converter."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase half-controlled (semi) converter can operate in",
     "options": [
      "Two quadrants",
      "One quadrant only",
      "Three quadrants",
      "Four quadrants"
     ],
     "answer": 1,
     "explanation": "V<sub>dc</sub> = (V<sub>m</sub>/π)(1 + cos α), which is always positive, and the current is unidirectional. Both voltage and current are positive, so only first-quadrant operation (rectification) is possible; it cannot regenerate.<br>It has inherent freewheeling action, which gives a better power factor than the full converter."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase semi-converter is fed from a 230 V RMS supply and operates at a firing angle of 60°. The average output voltage is approximately",
     "options": [
      "103.5 V",
      "207 V",
      "77.6 V",
      "155.3 V"
     ],
     "answer": 3,
     "explanation": "For a single-phase semi-converter: V<sub>dc</sub> = (V<sub>m</sub>/π)(1 + cos α).<br>V<sub>dc</sub> = (325.3/3.1416) × (1 + 0.5) = 103.5 × 1.5 = 155.3 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A freewheeling diode connected across an inductive load fed from a controlled rectifier",
     "options": [
      "Increases the ripple in the load current",
      "Allows the output voltage to go negative",
      "Prevents the output voltage from going negative and improves the input power factor",
      "Increases the reactive power drawn from the supply"
     ],
     "answer": 2,
     "explanation": "When the supply voltage reverses, the load current transfers from the thyristors to the freewheeling diode, so the output voltage is clamped at zero instead of going negative. The average output voltage is higher, energy stored in the inductance is delivered to the load instead of being returned to the supply, and the input power factor improves. The thyristors are also commutated at the voltage zero."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A three-phase fully controlled bridge converter is fed from a 400 V (line) supply. With continuous conduction at a firing angle of 60°, the average output voltage is approximately",
     "options": [
      "270 V",
      "540 V",
      "468 V",
      "135 V"
     ],
     "answer": 0,
     "explanation": "For a three-phase full converter: V<sub>dc</sub> = (3√2 V<sub>L</sub>/π) cos α = 1.35 V<sub>L</sub> cos α.<br>V<sub>dc</sub> = 1.35 × 400 × cos 60° = 540 × 0.5 = 270 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The three-phase AC to DC converter that requires a neutral connection of the supply is the",
     "options": [
      "Three-phase full converter",
      "Three-phase half-wave converter",
      "Three-phase semi-converter",
      "Three-phase dual converter"
     ],
     "answer": 1,
     "explanation": "In the three-phase half-wave (three-pulse) converter each thyristor is connected in one phase and the load is returned to the neutral of the supply or of the transformer star point.<br>The bridge circuits (semi and full converters) need only the three line conductors."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The effect of source inductance on the performance of a controlled converter is to",
     "options": [
      "Increase the average output voltage",
      "Eliminate the harmonics in the supply current",
      "Make the commutation instantaneous",
      "Introduce an overlap period and reduce the average output voltage"
     ],
     "answer": 3,
     "explanation": "Because of the source inductance the current cannot transfer instantly from the outgoing to the incoming thyristor.<br>During the overlap (commutation) angle μ both conduct, and the output voltage is the mean of the two phase voltages.<br>The average output voltage is reduced: for a single-phase full converter the reduction is (2ωL<sub>s</sub>/π)I<sub>d</sub>; for a three-phase bridge it is (3ωL<sub>s</sub>/π)I<sub>d</sub>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The supply current of a converter has an RMS value of 10 A and a fundamental component of 9 A RMS. If the displacement factor is 0.8, the input power factor is",
     "options": [
      "0.8",
      "0.9",
      "0.72",
      "0.89"
     ],
     "answer": 2,
     "explanation": "Distortion factor = I<sub>s1</sub>/I<sub>s</sub> = 9/10 = 0.9.<br>Input power factor = distortion factor × displacement factor.<br>Power factor = 0.9 × 0.8 = 0.72."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase full converter with a ripple-free load current operates at a firing angle of 60°. Its input power factor is",
     "options": [
      "0.45",
      "0.5",
      "0.9",
      "0.866"
     ],
     "answer": 0,
     "explanation": "With a constant load current the supply current is a square wave: I<sub>s1</sub>/I<sub>s</sub> = 2√2/π = 0.9. The fundamental lags the supply voltage by α, so the displacement factor = cos α = cos 60° = 0.5.<br>Power factor = 0.9 × cos α = 0.9 × 0.5 = 0.45."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The supply current of a rectifier has an RMS value of 10 A and a fundamental component of 9 A RMS. Its total harmonic distortion is approximately",
     "options": [
      "10%",
      "48.4%",
      "90%",
      "19%"
     ],
     "answer": 1,
     "explanation": "THD = √(I<sub>s</sub><sup>2</sup> − I<sub>s1</sub><sup>2</sup>)/I<sub>s1</sub>.<br>THD = √(10<sup>2</sup> − 9<sup>2</sup>)/9 = √19/9 = 4.359/9 = 0.484 = 48.4%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a dual converter operating in the circulating-current mode, the firing angles α<sub>1</sub> and α<sub>2</sub> of the two converters are related by",
     "options": [
      "α<sub>1</sub> = α<sub>2</sub>",
      "α<sub>1</sub> + α<sub>2</sub> = 90°",
      "α<sub>1</sub> − α<sub>2</sub> = 180°",
      "α<sub>1</sub> + α<sub>2</sub> = 180°"
     ],
     "answer": 3,
     "explanation": "A dual converter consists of two full converters connected in anti-parallel across the load, giving four-quadrant operation.<br>For their average voltages to be equal and opposite: V<sub>dc1</sub> = −V<sub>dc2</sub>, i.e. cos α<sub>1</sub> = −cos α<sub>2</sub>. Hence α<sub>1</sub> + α<sub>2</sub> = 180°. One converter rectifies while the other inverts."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The SCRs of a single-phase mid-point (centre-tapped) converter are rated at 1200 V peak. With a voltage safety factor of 2, the maximum permissible peak value of the secondary voltage of each half is",
     "options": [
      "600 V",
      "1200 V",
      "300 V",
      "150 V"
     ],
     "answer": 2,
     "explanation": "In a mid-point converter the non-conducting SCR has to block the voltage of both halves of the secondary: PIV = 2V<sub>m</sub>.<br>Permissible PIV = SCR rating/safety factor = 1200/2 = 600 V.<br>2V<sub>m</sub> = 600, so V<sub>m</sub> = 300 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An AC voltage controller converts",
     "options": [
      "Fixed AC voltage into variable AC voltage at the same frequency",
      "Fixed AC into variable frequency AC",
      "AC into DC",
      "DC into AC"
     ],
     "answer": 0,
     "explanation": "Thyristors or a TRIAC in series with the load control the RMS output voltage by phase control or on-off control. The frequency is unchanged.<br>Applications: lighting control, heating, speed control of fans and induction motors, soft starters."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase AC voltage controller feeds a resistive load from a 230 V RMS supply. For a firing angle of 90°, the RMS output voltage is approximately",
     "options": [
      "115 V",
      "162.6 V",
      "207 V",
      "230 V"
     ],
     "answer": 1,
     "explanation": "V<sub>o</sub> = V<sub>s</sub> [(1/π)(π − α + (sin 2α)/2)]<sup>1/2</sup>.<br>At α = 90° (π/2 rad): (1/π)(π − π/2 + 0) = 0.5.<br>V<sub>o</sub> = 230 × √0.5 = 162.6 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In integral cycle (on-off) control of a single-phase AC voltage controller fed from 230 V, the load is connected for 25 cycles and disconnected for 75 cycles. The RMS output voltage is",
     "options": [
      "57.5 V",
      "199 V",
      "172.5 V",
      "115 V"
     ],
     "answer": 3,
     "explanation": "Duty ratio k = n/(n + m) = 25/(25 + 75) = 0.25.<br>V<sub>o</sub> = V<sub>s</sub>√k = 230 × √0.25 = 230 × 0.5 = 115 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase AC voltage controller using two thyristors in anti-parallel feeds a resistive load of 10 Ω from a 230 V RMS supply. The maximum average current of each thyristor is approximately",
     "options": [
      "23 A",
      "16.3 A",
      "10.35 A",
      "32.5 A"
     ],
     "answer": 2,
     "explanation": "The thyristor current is maximum at α = 0°, when each thyristor conducts a full half-cycle.<br>Average thyristor current = (1/2π)∫ (V<sub>m</sub>/R) sin θ dθ, from 0 to π = V<sub>m</sub>/(πR).<br>I<sub>T(av)</sub> = 325.3/(3.1416 × 10) = 10.35 A."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A cycloconverter converts",
     "options": [
      "AC at one frequency directly into AC at another frequency, without a DC link",
      "AC into DC",
      "DC into AC",
      "DC into variable DC"
     ],
     "answer": 0,
     "explanation": "A cycloconverter is a single-stage (direct) frequency changer made of phase-controlled converters connected in anti-parallel.<br>It is mainly used as a step-down frequency changer for low-speed, high-power AC drives such as cement mills and rolling mills."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The number of thyristors required for a three-phase to three-phase cycloconverter using three-pulse converter groups is",
     "options": [
      "6",
      "18",
      "12",
      "36"
     ],
     "answer": 1,
     "explanation": "Each output phase needs a positive and a negative group; each three-pulse group has 3 thyristors, so 6 thyristors per output phase.<br>For three output phases: 3 × 6 = 18 thyristors.<br>(With six-pulse bridge groups, 36 thyristors are required.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a step-down cycloconverter, the thyristors are turned off by",
     "options": [
      "Forced commutation using capacitors",
      "Negative gate pulses",
      "Load commutation only",
      "Natural (line) commutation"
     ],
     "answer": 3,
     "explanation": "In a step-down cycloconverter the output frequency is lower than the supply frequency, and each thyristor is commutated naturally when the supply voltage reverse biases it. No commutation circuit is needed. The output frequency is limited to about one-third of the supply frequency.<br>A step-up cycloconverter needs forced commutation."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A step-down chopper is fed from a 200 V DC source. If the on-time is 2 ms and the chopping period is 5 ms, the average output voltage is",
     "options": [
      "80 V",
      "120 V",
      "126.5 V",
      "500 V"
     ],
     "answer": 0,
     "explanation": "Duty cycle D = T<sub>on</sub>/T = 2/5 = 0.4.<br>Average output voltage V<sub>o</sub> = D V<sub>s</sub> = 0.4 × 200 = 80 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "For the step-down chopper with a 200 V source and a duty cycle of 0.4, the RMS value of the output voltage is approximately",
     "options": [
      "80 V",
      "126.5 V",
      "200 V",
      "32 V"
     ],
     "answer": 1,
     "explanation": "The output is a rectangular pulse of height V<sub>s</sub> for the fraction D of each period. V<sub>rms</sub> = V<sub>s</sub>√D = 200 × √0.4 = 200 × 0.6325 = 126.5 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A step-down chopper operating at 500 Hz from a 240 V source gives an average output voltage of 60 V. The off-period of the chopper is",
     "options": [
      "0.5 ms",
      "2 ms",
      "1.5 ms",
      "0.25 ms"
     ],
     "answer": 2,
     "explanation": "Duty cycle D = V<sub>o</sub>/V<sub>s</sub> = 60/240 = 0.25.<br>Chopping period T = 1/f = 1/500 = 2 ms.<br>T<sub>on</sub> = DT = 0.5 ms.<br>T<sub>off</sub> = T − T<sub>on</sub> = 2 − 0.5 = 1.5 ms."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The DC-DC converter shown in the figure operates in continuous conduction with V<sub>s</sub> = 24 V and a duty cycle of 0.4. The output voltage V<sub>o</sub> is",
     "options": [
      "60 V",
      "40 V",
      "14.4 V",
      "9.6 V"
     ],
     "answer": 3,
     "explanation": "The switch is in series with the source, followed by a freewheeling diode, an inductor and a capacitor: this is a buck (step-down) converter.<br>In continuous conduction, V<sub>o</sub> = D V<sub>s</sub>.<br>V<sub>o</sub> = 0.4 × 24 = 9.6 V.",
     "figures": [
      "data:image/png;base64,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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The DC-DC converter shown in the figure operates in continuous conduction with V<sub>s</sub> = 12 V and a duty cycle of 0.6. The output voltage V<sub>o</sub> is",
     "options": [
      "30 V",
      "7.2 V",
      "20 V",
      "18 V"
     ],
     "answer": 0,
     "explanation": "The inductor is in series with the source and the switch is across the supply after the inductor: this is a boost (step-up) converter.<br>When S is on, the inductor stores energy; when S is off, the inductor voltage adds to the source voltage and feeds the load through the diode.<br>V<sub>o</sub> = V<sub>s</sub>/(1 − D) = 12/(1 − 0.6) = 12/0.4 = 30 V.",
     "figures": [
      "data:image/png;base64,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qKmpiYqKUrs+INQE7xykjGgcPHjw119/HdgtoyWMlPIoKMNmp0+fbrFYampq1q5dq1zWf/vttyMjIx9++OFg7A6A5KKiorKyst54442KiorCwsImj9YvKSlR4ml6ejrxFNBWp06dKioqamtrtS4Earh8+bLHEW/9+vVr8kSm48ePV1dXN55zyy23KK2HIAlKD9XhcNx4441nzpzp379/aWlpQ0NDQkLCmDFj3EMldEBPf6YAKigpKVFuNjWbzdnZ2UOHDlUeLFVYWDh16lQlofJeKKCVgncOGj58+K5du7p3737u3LnAbhkt0bCHevr06RkzZhw8eLCsrEwI0a5du9tvv71Pnz5Lly6NiYlpvOZ777338ccfl5aWnjhx4qabbho0aNDLL7988803+1mwF0FJqEKI+fPnL1iwQAixa9eu6urqsWPHlpaW9u/fPxj70gQJFbhW7kv5QgiTyTRlypScnBz3E1LNZnOT4ZUAWhK8c9CcOXMWLVokhDh58mTv3r0Du3F4pPlV/oaGhptvvtlms3Xt2rW8vLx9+/Ytrfncc88tX7789OnTQe2eKgI/Ukrx5JNPtm3bVgiRnZ2dk5MzfPhw7/H03LlzNpvtypUrQaoHgOY2btyotFGFEBUVFfPmzWscT9etW6ddaQD+rz/96U/KxMaNG72vuWTJEvqs+hAeHj558mQhRHV19YcfftjSag6H49133504caIK8VQEL6HGxsb+4Q9/EEJs2LDh888/9/KQqSNHjgwaNGjixIkzZ8684YYbli9fHqSSAGgrPj6+qKjIarUqF1gUWVlZVqu1qKio+VOoAKhv0KBBv/vd74QQr7/++s8//+xlzVdffZXbVXUjMzNTeb1tkwcxNbZhw4azZ8+qNuQ9WFf5hRAWi2XYsGFCiNjY2BMnTrT0MkOlvao84X///v0FBQWzZs0KUkkBxFV+wB8cQYA/gnoEVVVVDRky5Pjx45mZmatWrXLvq7HKysrrr7/+9OnTvIXHf5pf5VdMmjTp/fffF0Ls27fvjjvuaL7C8OHDw8PDd+zY4V+NrRWsHqoQIjU19fbbbxdCPPHEE17etX306NH6+npl+o477vjrX/8avJIAAIB3MTExX3zxxdChQ995553Ro0d/8803jZfa7faPPvro3nvvFUIot/NBH5566illwmMb9dChQ7t27VLzvUtBTKhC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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A buck-boost converter operates in continuous conduction from a 24 V source with a duty cycle of 0.6. The magnitude of the output voltage is",
     "options": [
      "14.4 V",
      "36 V",
      "60 V",
      "16 V"
     ],
     "answer": 1,
     "explanation": "For a buck-boost converter, V<sub>o</sub> = −V<sub>s</sub> D/(1 − D).<br>|V<sub>o</sub>| = 24 × 0.6/(1 − 0.6) = 24 × 1.5 = 36 V.<br>The output is higher than the input for D &gt; 0.5 and lower for D &lt; 0.5."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The DC-DC converter whose output voltage polarity is opposite to that of the input is the",
     "options": [
      "Buck converter",
      "Boost converter",
      "Forward converter",
      "Buck-boost converter"
     ],
     "answer": 3,
     "explanation": "In the buck-boost converter the inductor is connected across the source during the on-period and across the load during the off-period.<br>The inductor current flows through the load in the reverse direction, so the output voltage is negative with respect to the common terminal.<br>(The Cuk converter also gives an inverted output.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A buck converter operates from a 20 V source at a duty cycle of 0.5 and a switching frequency of 20 kHz. If the inductance is 1 mH, the peak-to-peak ripple in the inductor current is",
     "options": [
      "0.5 A",
      "1 A",
      "0.25 A",
      "0.125 A"
     ],
     "answer": 2,
     "explanation": "V<sub>o</sub> = D V<sub>s</sub> = 0.5 × 20 = 10 V.<br>During the off-period the inductor voltage is −V<sub>o</sub>: ΔI<sub>L</sub> = V<sub>o</sub>(1 − D)/(fL).<br>ΔI<sub>L</sub> = (10 × 0.5)/(20 × 10<sup>3</sup> × 1 × 10<sup>−3</sup>) = 5/20 = 0.25 A."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A DC-DC converter draws 5 A from a 24 V battery and delivers 2.3 A to a load at 48 V. The efficiency of the converter is",
     "options": [
      "92%",
      "96%",
      "88%",
      "46%"
     ],
     "answer": 0,
     "explanation": "Input power = 24 × 5 = 120 W.<br>Output power = 48 × 2.3 = 110.4 W.<br>Efficiency = 110.4/120 = 0.92 = 92%. (Power lost in the converter = 9.6 W.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A power switch blocks 200 V when off and carries 10 A when on. If the sum of its turn-on and turn-off times is 1 μs and it is switched at 20 kHz, the switching loss, assuming linear transitions, is",
     "options": [
      "40 W",
      "20 W",
      "10 W",
      "2 W"
     ],
     "answer": 1,
     "explanation": "With linear voltage and current transitions, the energy lost per transition is ½VI × (transition time).<br>Switching loss = ½ V I (t<sub>on</sub> + t<sub>off</sub>) f.<br>P<sub>sw</sub> = 0.5 × 200 × 10 × 1 × 10<sup>−6</sup> × 20 × 10<sup>3</sup> = 20 W.<br>The switching loss is proportional to the switching frequency."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The flyback converter used in switched mode power supplies is derived from the",
     "options": [
      "Buck converter",
      "Boost converter",
      "Cuk converter",
      "Buck-boost converter"
     ],
     "answer": 3,
     "explanation": "If the inductor of a buck-boost converter is replaced by a two-winding coupled inductor, the flyback converter is obtained: energy is stored in the core during the on-period and delivered to the output during the off-period.<br>It provides isolation and is used for low powers (up to about 150 W). The forward converter is derived from the buck converter."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The high efficiency of a switched mode power supply compared with a linear regulated supply is mainly because",
     "options": [
      "It operates at the mains frequency",
      "It uses a larger transformer",
      "Its power transistor operates as a switch, either fully on or fully off",
      "It has no filter capacitor"
     ],
     "answer": 2,
     "explanation": "In a linear supply the series transistor operates in the active region and drops the excess voltage, dissipating a large power.<br>In an SMPS the transistor is either saturated (low voltage across it) or cut off (no current), so its dissipation is small: efficiencies of 70 to 95%.<br>The high switching frequency (tens of kHz) also makes the transformer and filter small and light."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The type of inverter that has inherent protection against a short circuit at its output terminals is the",
     "options": [
      "Current source inverter",
      "Voltage source inverter",
      "PWM voltage source inverter",
      "Half-bridge inverter"
     ],
     "answer": 0,
     "explanation": "A current source inverter is fed through a large series inductor, which keeps the DC link current constant.<br>A short circuit at the output therefore cannot cause a sudden rise of current, and the fault current is limited to the controlled DC current.<br>In a voltage source inverter a short circuit discharges the DC link capacitor through the devices, so fast protection is essential."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase half-bridge inverter is fed from a total DC voltage of 100 V and supplies a resistive load. The RMS value of the fundamental component of the output voltage is approximately",
     "options": [
      "50 V",
      "45 V",
      "90 V",
      "63.7 V"
     ],
     "answer": 1,
     "explanation": "The output is a square wave of amplitude V<sub>dc</sub>/2 = 50 V.<br>Fundamental RMS value = (4/π)(V<sub>dc</sub>/2)/√2 = 2V<sub>dc</sub>/(√2 π) = 0.45 V<sub>dc</sub>.<br>V<sub>1</sub> = 0.45 × 100 = 45 V.<br>(The total RMS output voltage is V<sub>dc</sub>/2 = 50 V.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase full-bridge inverter producing a square-wave output is fed from 200 V DC. The RMS value of the fundamental component of the output voltage is approximately",
     "options": [
      "200 V",
      "90 V",
      "254.6 V",
      "180 V"
     ],
     "answer": 3,
     "explanation": "The output is a square wave of amplitude V<sub>dc</sub>.<br>Fundamental RMS value = 4V<sub>dc</sub>/(√2 π) = 0.9 V<sub>dc</sub>.<br>V<sub>1</sub> = 0.9 × 200 = 180 V. (The total RMS output voltage is 200 V.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the single-phase full-bridge inverter shown in the figure, the output voltage v<sub>o</sub> is equal to +V<sub>dc</sub> when the switches that are closed are",
     "options": [
      "S<sub>1</sub> and S<sub>4</sub>",
      "S<sub>1</sub> and S<sub>3</sub>",
      "S<sub>1</sub> and S<sub>2</sub>",
      "S<sub>3</sub> and S<sub>4</sub>"
     ],
     "answer": 2,
     "explanation": "v<sub>o</sub> is positive when terminal A is connected to the positive rail and terminal B to the negative rail.<br>A is connected to the positive rail through S<sub>1</sub>; B is connected to the negative rail through S<sub>2</sub>.<br>With S<sub>1</sub> and S<sub>2</sub> closed, v<sub>o</sub> = +V<sub>dc</sub>. With S<sub>3</sub> and S<sub>4</sub> closed, v<sub>o</sub> = −V<sub>dc</sub>.<br>(S<sub>1</sub> and S<sub>4</sub>, being in the same leg, must never be closed together, as that would short-circuit the source.)",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAs8AAAGRCAIAAAAVfMn6AAAACXBIWXMAAB7CAAAewgFu0HU+AAAgAElEQVR4nO3deXxM9/7H8e9kEUSCNjRUJIitdoqrieIKaitqu9E2qlU7peqWLmkm91K6XFrUvi/V4ipqr61Eya0tqdYaIZpFgkQEkRnz++P8fnPnFzEi5nvOmcnr+YfHnMWcT+acfPOe7/mecwwWi0UAAABI46Z1AQAAwMWRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoAAABykTYAAIBcpA0AACAXaQMAAMhF2gAAAHKRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoANGMymWJiYho1ahQdHZ2enq51OQCcRkxMTIcOHaKjoxMTE7WupVAMFotF6xqAYic9PX3OnDlz5sxJTU21zgwLC4uKigoJCdGwMAB6lpOTs2TJksmTJ9s2HQ0bNvz00087duzo4eGhYW32kTYAteXk5JQpU+ZhS41GY2RkpJr1AHAKJpMpICDANmfYGjNmzFdffaVySYVH2gDUtnr16ldfffVhS/39/ZOSkvT8HQWAJmJiYkJDQ+2scOvWLW9vb9XqeSyM2wDUNm3aNDtLU1NTjxw5oloxAJxFVFSU/RU2btyoSiFFQd/GEzEYDFqXAACAEEL4+/unpKRoXUXB6NsAAMAVtGvXzmQyaV1FwejbKDo6NgAA+qHnUV96rMnpkNhQePZHlStWrVo1YMAA1UoC4BQaNWoUFxdnZ4Xhw4frM2oIzqQAKvPw8Bg+fLj9dfr166dOMQCcyKeffmp/hUe2LRoibQBqGz9+vJ2lRqNRt99OAGioY8eOdpaGh4dXqFBBtWIeF2kDUJu3t/fBgwfDw8Pzzff39585c6b9LAKg2PLw8Lh48WKBTYfRaFywYIEmVRUSo0SLzjpKlM8QRZOenl6xYkXl9cGDB1u2bEmvBoBHUu5fPnr0aCHEli1bdH7PcgVpo+hIG3hyHEUAikZpPZyl6eBMCgAAkIu0AQAA5CJtAAAAuUgbAABALtIGAACQi7QBAADkIm0AAAC5SBsAAEAu0gYAAJCLtAEAAOQibQAAALlIGwAAQC7SBgAAkIu0AQAA5CJtAAAAuUgbAABALtIGAACQi7QBAADkIm0AAAC5SBsAAEAu0gYAAJCLtAEAAOQibQAAALlIGwAAQC7SBgAAkIu0AQAA5CJtAAAAuUgbAABALtIGAACQi7QBAADkIm0AAAC5SBsAAEAu0gYAAJDLQ+sCAN0xGAyuvVGLxaLatoDig6bDDvo2AACAXKQNAAAgF2dSgIdyvTMOmvT0AsUNTceD6NsAAABykTYAAIBcpA0AACAXaQMAAMhF2gAAAHKRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoAAABykTYAAIBcpA0AACAXaQMAAMhF2gAAAHKRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgl4fWBQDFSFZW1qFDhxISEu7evevr6+vn51enTp2aNWt6ePCbCOChXKDpcJpCAaeWm5s7ceLEuXPnli1btlmzZuXKlbt06dKJEydycnKCg4PPnTundYEA9Mhlmg7SBqCG/v37b9y48f333zcajV5eXsrMa9eujRs37ueff9a2NgC65TJNh8FisWhdg7MyGAzKCz5DF+PwPRsTExMaGlrgF5GjR4/27t07MTHRIRt6JOVH44gFZKDpsINRooB0sbGxQohq1ao9uKhRo0bdunVTvSIATsCVmg7SBiCdm5ubECI2NjYtLS3fIg8Pj1mzZmlRFAC9c6Wmg7QBSNe0aVMhRFZWVmho6OHDh7UuB4BzcKWmg7QBSNe6deuePXsKIc6fP9+qVauQkJD58+ffuHFD67oA6JorNR2MEi06Rom6Khl7NjMz880339ywYYN1TsmSJfv16xcdHR0YGOiorTwSo0QBeWg67L0D7U6RkTZclbw9u3v37tmzZ2/evNlkMilzfHx8Fi1a1LdvX8du6GFIG4A8NB323oF2p8hIG65K9p7NyMhYu3bt9OnTlavaPD094+Li6tSpI2Nb+ZA2AHloOuxg3AagNj8/v+HDh58+fXrSpElCiLy8vHnz5j24WkJCguqlAdAv+03H3bt3//jjj9jY2ISEhLy8PO3KLBhpA9CGm5vblClTevToIYSIj4+3XZSQkNCnT5+QkBCNSgOgXwU2HUeOHHn66affe++97777bvz48QEBAQsXLtS0zPxIG4B0W7du3bFjR4GL2rRpI2z6J00m00cffTR27Njz589zvgMo5grfdNy5c2fIkCFbtmz58ssvN2zY8Pbbbw8dOvTkyZPq1foopA1Aut9//912SLmt7OxsIUTNmjWVSYvFMnr06E2bNtWvX1+9+gDoUuGbjmrVqkVERFiXtm/f/v79+4cOHVKhyELiqWyAGg4dOmQ2m93d3W1nms3m9evXCyHCw8OVOZ6ens8884wG9QHQpUI2HYGBgbYXxN69e1cIUa5cORUrfQT6NgA1xMfHt23bdvfu3WazWZmTmJj4yiuvxMXFDR8+XOkUBYB8itB0mEym+fPn16hRQxnboROkDUC6sLCw8PDwCxcuhIWFlS9fvn79+s8++2y1atVOnz49f/78b775RusCAejR4zYd33//fbt27QICAkqVKhUbG1u6dGlNyi4Q99soOu634ark7dmbN29evXo1IyPDzc0tICCgUqVKD1vztdde++mnn1JTUx1bAPfbAOTRvOnIzc1NT08/e/bs9OnTL1269P333zvqbhzc3UtLpA1XpYc9S9oAnI4emg5FXl5e7dq1q1atum/fPoe8IXf3AgAA/4+np2fjxo2PHDmidSH/RdoAAMC5ffbZZ7du3bKdk5GR4evrq1U9DyJtAADg3K5cuXLw4EHr5PHjx3/55ZchQ4ZoWFI+3G8D0JGsrKx//vOfqamp+/btu3HjRv/+/f39/QcNGtS4cWOtSwOgX0FBQRERES1btqxSpUpqauqxY8emTp06btw4rev6L0aJFp1+BgTBsVx4zzJKFJBH26bDbDanpaVlZ2f7+fk9/fTTjn1zrknRkgv/TSrmXHjPkjYAeWg67GDcBgAAkIu0AQAA5CJtAAAAuUgbAABALtIGAACQi7QBAADkIm0AAAC5SBsAAEAu0gYAAJCLtAEAAOQibQAAALlIGwAAQC7SBgAAkIu0AQAA5PLQugBAv6zPjwaAwqPpeBB9GwAAQC76NoD8LBaLatuyfgdSc6MAZFD5t1hpPZyl6aBvAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoAAABykTYAAIBcpA0AACAXaQMAAMhF2gAAAHKRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoAAABykTYAAIBcpA0AACAXaQMAAMhF2gAAAHKRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXB5aFwBAll27dp05c0Z53bNnzypVqmhbD+Ayrl69euzYsQIXeXp6li5dunLlygEBAW5ufKX/X6QNwDWZzeaBAwempKQok0lJSdOmTdO2JMBlXLx48eOPPz537lxWVtbD1ilfvnzXrl0jIyNr1qypZm36ZLBYLFrX4KwMBoPygs8QRSbvKNqyZUu3bt2sk5UqVUpKSnJ3d3fsVoDiLCMjo0KFCsrrEiVKnDp1SgiRkpLy3XffzZ49W5nv4+MTGxtbp04dh29daT2c5Q8QnTyAa1q8eHGVKlWqVaumTKakpGzfvl3bkgAXZjAYgoODg4ODW7duPWvWrA4dOijzs7OzP//8c21r0wPSBuCCMjIyfvzxx4iIiNdee806c8mSJRqWBBQrISEh1tdnz57VsBKdIG0ALmjlypX37t0bOHDg66+/bp25efPma9euaVgVUDxVrVpV6xK0xyhRwAUtWbLkhRdeqFWrlhCiRYsWsbGxQoh79+6tWrVqzJgxWlcnkXUcDPTMWYYaPAllDIdiwIABGlaiE/RtOJPk5OTs7Gytq4DeHTt2LC4u7o033lAmbbs3OJkCqGDTpk0bNmxQXo8fP75r167a1qMHXJNSdOpfk1K/fv1hw4aNGjVKnc1BBTKOolGjRi1evDglJaVs2bJCiIyMjMqVK+fl5SlLjx071qRJE0dtS2+ca5R+ceN61/HZXpNiMBiU3sS0tLTMzEwhRO3atadNm9ajRw9JW3euo52+DcCl5Obmfvvtt7169VKihhDCz8/vpZdesq5A9wYgg5ubW1hYWFhYWL9+/V566SUvL68zZ8707du3a9euv/76q9bVaY9xG4BL+eGHH65fv96iRYsTJ05YZ7Zo0WLz5s3K69WrV3/xxRclSpTQqEDANXl4eMyaNcs6eenSpRdeeCE5OXnr1q27du3avHlzp06dNCxPc6QNwKUoXRdjx4592ArXrl3btGlTnz59VCwKKHYCAwMjIyOHDRsmhMjLyxs9enQxvw6WtAG4jitXruzatSsiImLQoEH5Fv3rX/+ydm8sWbKEtAHI1rRpU+vrc+fOpaenWwd5FEOkDV3z8/OznczMzJw4cWJUVJR1Tnh4+MyZM9UuC3q1bNmy+/fvjx079sFxoLm5uda0sWPHjuTk5MqVK6teIFCM5Lse28OjWP/BLdY/vP7NnTvXdvLdd9/t2LGj7Yi/oKAgtWuCji1durRu3boFXnISFhZWuXLl5ORkIYTZbF6+fPnEiRNVLxAoRi5cuGB9HRAQUL58eQ2L0RxpQ9fydXdHRUU1btyYPnAU6MCBA+fPn588eXKBS93d3QcMGPDFF18ok0uXLiVtAPKYzeZvvvnGOvnuu+9qWIwekDYAV3Dt2rUZM2YIIWrWrHnz5k1fX998K+Tk5NSvX986eebMmTVr1vTp06eY9+4CRZaVlXX8+HHrpNlsXrRokZeXl7u7e0pKyrp163755RchhMFgeOedd1z7Hr6Fwd29io67e+HJOeoocnNzs32HPXv2tGvXzjp5/fp1Pz+/BzcxaNCgxYsXP8l29ca57ndU3LjS3b1+/PHH7t2721nB3d09ODi4Xbt2gwcPbtasmYwanOto52sN4Aru379vZ+lTTz1lfwUAj6Vbt27WP/MWi8VkMpnNZuVfs9ns6elZpkwZntpji7ThTIYOHdq8eXOtqwAA/JfBYPD09PT09NS6EF3jTErRuVKvILTCUeRYztW3XNxwtDuWcx3tPCcFAADIRdoAAABykTYAAIBcpA0AACAXaQMAAMjFFbAA4Jo2bNiQm5urvO7Xr5+bG18voZnieAWsPu+4Ugx3BATXBDqaTq4J3LJlS3p6er6Z3bt3f/rpp9UsY9++ffHx8co9s+/cuVOyZEk1t/4gjnbH0snRXkikDb0ohjsCwuZozMvL45ElT04n7e/u3btjY2MXLlyYkJBQo0aNiIiIwMDAnj17li1bVv1ilM+EtOFicnJyypQpI5yn6SiOHWsWXdL6U4HaYmJiOnToYJ0MCAiIjo7OycnRsCQ4Svv27SdNmtSgQQMhROPGjSMjIwcOHKhJ1IDriYmJGTBggBI1hBCenp7R0dEP9qXpTXFMG4C2TCZTpUqVQkNDf/rpJ+vM1NTUTz75pEyZMqtXr9awNgB61qFDh9DQ0G+//dZ25ieffFKxYsVZs2ZpVVVhkDYAtR05ciQ1NfVhS6dNm6ZmMXB57u7uWpcAx4iPj7f9ipLP5MmTTSaTmvU8Fic42QO4mBEjRthZGhcXFx8fr3TCo1jZvn37+vXrExISLBZL9erVe/Xq1bVrV9sVTpw4sWXLljNnzly/ft3Nza1evXrDhg0LDAy0XSctLW3BggVHjhzJzMwsU6ZMUFCQu7u72WxW90eBFAsXLrSzNDU1defOnV26dFGtnsdC3wagqsTExLi4OPvrfPrpp+oUA50wm839+/fv0qWLj49PZGTkpEmT8vLyunXr1rdvX9tvqytXrlyxYkWrVq3+/ve/9+jR4+uvv27RooXtCfsDBw7Url175syZnTt3njJlyoQJE0JCQu7du6fFzwQHy8nJ+frrr+2vM2nSJHWKKQqtB0cCxYvRaNT6l971ab2T/1ePHj2EEL17937kmp999pkQYty4cbYzBwwYIISYOnWqdc748ePXrl1rnRwyZIgQ4quvvlImMzMzn3nmGTc3t2PHjtm+j/KZ3Llz54l+GEfQ7ogoLsLCwvLy8rTezwWjbwNQVXBwsNYlQF8sFsuMGTOEEIMGDbKdP3r0aPF/YUKZM3bs2G7dullXqF69uhAiISFBmVy5cmVaWlqHDh2aNGmiTuXQGzujOjTHuA1AVcr3XfuMRmNkZKQKxbgefd5Nx74LFy4kJye7u7vXrVvXdn6TJk0MBkNKSsqFCxeUkFqlShXbFZThn9ZTLfv27RNChIaGqlP2k7DQz/H4TCZTQECAnQHmQogxY8bo9t4b9G0AqvL29n7kyZTx48erUwz0ICkpSQhRtmzZfH8nvLy8fH19hRBXrlxR5uTk5Hz77bcTJkx44403+vTps2TJEtv1ExMTxQOJBC7Dw8Pjww8/tL/OuHHj1CmmCBwTguLj4x8c8xwQEJDvNr3Xrl1Tfq+s/P39/f39HVID4CwiIiI++eSThy0NDw/39vZWsx5oKy8vTzzkOlVPT08hhDLM8/z58+3atbt9+/aHH37YvXt3X1/fVatW/f7779aV79y5I4QoUaKESnVDdYMGDVLOrxWoYcOGQUFBKpbzeByTNubPnx8bG3v06FElczRq1KhmzZrjxo174YUXbFc7c+bM9OnTz5w5Ex8f7+fn9/zzz48ePVq3l+sAkgQFBRmNxjlz5jzYKRoWFjZlyhRNqoLKZs6c2a5du/r165cvX14IUeBtZLOzs4UQygoff/zxlStXFixYMHjwYGVpvpP0ys0lb968KbtyaMXb23vVqlXjx49/sOlo2LDhxo0bNamqsBw44vS1115T3vPw4cN2Vtu5c6cQYv/+/Q7cNOB08vLyDh48aP1NNBqNV69e1boop+fwZu1J2L8mpVmzZrGxsRaLJScnRzmHkpaWZrvC5cuXhRDu7u63bt2yWCzKqA7b600+//xzIcTIkSOVyddff9120kr5THR1TYrWhTi9gwcPhoWFWZuOixcval3Rozly3MaoUaOUF998842d1ebMmVOvXr0XX3zRgZsGnI6Hh0dISIh1MjIyskKFChrWAzXduXPn5MmTSm9E6dKllbt45eur2Lx5sxCia9euypk15d8bN2487D07d+4shFi3bt2tW7dk1g7thYSE7Nq1S3kdGRmp5xMoVo5MGy1btmzevLkQ4vvvv79+/XqB6/z555+bN28eOXKkA7frcAYJtP6ZAGjDbDbf+j/Z2dkZGRkXLlxYsWKFyWSyPlhr2rRpPj4+H3/8sXVk26lTp4xGo4+Pj3IrDiFEy5YthRBGo/HUqVOnTp1auXLlmjVrbDfUp0+fRo0apaWlde/e/dixY9nZ2ZcvX863DqAZx3aVLF26VHnbL774osAVIiMjfXx8srOzHbtdx9L/5wyXwRHiWDr5MMePH1+rVq1HPqDk+vXr1v9y/PjxkJCQkiVLhoaGtmjRwsPDo02bNidPnrSukJyc3KhRI+U/uru79+vXb926dUIIPz+/v/3tb8o6KSkpXbp0sX698fHx+fDDD5Uvvq1bt969e7faH8T/x9HuWM71YRosDv3jmpubW6VKlYyMjODg4LNnz+b7Tm8ymQIDA3v16qXzR9XJ6Ipw7OcMl2E92DhCHEL5PJ33w0xLS0tMTHRzc6tevXq+a/qEEGaz+dy5c1lZWbVr1y5XrtzD3uTq1asJCQklSpSoV6+el5eX5JIfA0e7YznX0e7gtCGEmDRp0tSpU4UQO3bs6Nixo+2idevW9e3b99SpU88995xjN+pYpA2ohvbXsZyr/S1uONody7mOdsenjcuXL1evXt1sNvfs2XPDhg22i/76179aLJa9e/c6dosOR9qAamh/Hcu52t/ihqPdsZzraHf8vUSrVq3avXt3IcTmzZutt8ATQpw+fXrv3r06Hx+qKORZqMdaX8MfBwAAbUm5c7lyKazZbF6wYIF15pw5cypXrtyzZ0/7/3fdunVRUVFRUVEnTpyQURsAAFCZlLTRvn175UY0CxYsUJ4YdPv27eXLlw8ZMuSRD4zp3bt3aGio0WgkbQAA4BpkPZVNOWOSkpLyww8/CCFWr15969att99++5H/0WAw+Pn5SaoKAACoT1baiIiI8PHxEULMmTNH+bdXr16VK1cuzP/lXlgAALgSWWnDx8cnIiJCCLFnz55ly5YdO3ZsxIgR9v/LvXv3EhMTMzIyCrwlzs2bNy9cuJCcnPzgw2YBAICeOeYZsAUaNWrU7NmzhRBDhw597rnn2rZt+7A1TSbT+++/v3z58ueff7506dLJycm2S8+cOTN8+PDk5OSmTZumpqYePnx4w4YNnTp1klc5AABwIIlpo06dOu3bt9+9e3dubq79jo2JEyd+9dVXBw4caNWqlRDixIkTTZo0URZdu3atbdu2TZs2jY+P9/T0FEJERUXduXNHXtkAAMCxZJ1JUSiXwlrPqhTozp07c+bM6dixoxI18lm0aFFqaupHH32kRA0hRO/evatWrSqpYAAA4HAS+zaEEN27dw8MDOzatasyYrRA8fHxt2/fbtq0aYFLDx06JISwPotICNGgQQOH1wkAAOSRmzbc3d2XLVumPIHwYZRn0z/4/CFFZmaml5dX6dKlZZQHAABUIDdtCCHatGljf4VSpUoJITIzMwtcWq5cuXv37t29e7dkyZKOLw4AAMgnd9xGYdStW9dgMBw/frzApc2bN7dYLDExMSpXBQAAHEX7tFGxYsUuXbps3bp1+/btypxbt25Zl7711lvly5cfPXr0b7/9Zp2Zm5urdpUAAKCopJ9JKYxFixaFh4d37tw5KCjI19e3devWQoilS5cGBweHhobu2rVr2LBhDRs2fPbZZ5966imDwRAZGfnKK69oXTUAneJ+xIDeGPTzMPS0tLSsrKxq1apZL3a1lZ6enp6e7ufnV7FiRfVrK5C1RdPPZwinw1HkWOQMp8DR7hDK0e4sH6aO0obT4e8EnhxHkWORNpwCR7tDOFfa0MWZFABwCGdpeYHiRvtRogAAwLWRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoAAABykTYAaGnPnj09e/bMy8vTuhAAEpE2AGjp8uXLGzduNJvNWhcCQCLSBgAAkIu0AQAA5CJtAAAAuUgbAABALg+tCwBQjCQlJTVp0sR2Tm5urhCiSpUqtjMbNGiwd+9eVSsDIBNpA4B6fH1933vvPds5R48eXbdu3dixYz08/tscPfPMM6qXBkAig8Vi0boGZ2UwGJQXfIYoMo6ipUuXDho06M6dOyVLltS6FrV98MEHhw4dsk6WKlVq3rx5VatWFUIsWbJkxYoV9+/fF0J4eXmtWLGiYsWKmhWqqeDg4Lt37xZy5VatWq1du1ZqPfqhtB7O0nTQtwEA2pg8efLixYsHDx4shJg1a9awYcPc3d2VRYMGDerbt2/nzp3NZvP27duLYRSzevHFF+/du1fIlevWrSu1GBQZfRtFx7dSPDmOouLctyGEMJvNNWrUuHTpUufOnbdu3Wq7KCUlpWrVqsuXLw8PD9eqPOiZc/VtcE0KAGjG3d191KhRQojt27dfuHDBdtGiRYv8/Pz69OmjUWmAI5E2AEBLgwcP9vb2tlgss2fPts68f//+woULhw4d6unpqWFtgKOQNgBoqUuXLgcOHPDy8tK6EM2UK1du4MCBQoglS5bcvn1bmbl9+/bk5OShQ4dqWhrgMIzbKDrOuOPJcRRBCHH27Nk6depYLJZ58+YNGTJECNGjR49SpUqtWbNG69KgX4zbAAA8hlq1ar300ktCCOVkyp9//rllyxZlPAfgGujbKDq+leLJcRRBsXPnzk6dOgkh9u/fv3fv3g0bNpw4cULroqBr9G0AAB5Px44dn3vuOSHE119/vWjRIjsdG8nJyZcuXTKZTCpWBzwp0gYA6MKYMWOEEOvXr79169arr7764AorV66sXr36oEGDRo4cWaVKlQ8++MBsNqteJlAU3EsUAHQhIiLigw8+uH79+ptvvlmqVKl8S7dt2/b666//+9//7tWrlxDi119/DQkJ8fDwiI6O1qJY4PEwbqPoOOOOJ8dRBFuTJk367LPPzp07V7169XyLwsLCzpw5k5SUZJ3To0eP/fv3Z2Rk2D7QDsUH4zYAAEUxYcKEffv2PRg1hBD/+c9/atasaTunXr16WVlZ586dU6s6oOhIGwCgF0899VTr1q0fnG+xWG7evJnv9Iq3t7cQIisrS6XigCdA/xuQn/Xshqtu1Fm6XmFlMBh8fX2tdxpV5OTkCCHKli2rUVHIj6bDDvo2AMAJNG/ePN9Jkz/++MPX1zff6RVAn0gbAOAExo4d++eff27atEmZ/O2337Zv3z5y5EiGiMIpcE1K0XE1gaty4T3rXIPYkc/8+fONRuNf/vIXT0/P/fv3v/rqq1OnTiVt6AdNh713cL0PRTUufGAVcy68Z0kbzs5sNickJNy/fz8oKKg4PzhXn2g67L2D630oqnHhA6uYc+E9S9oA5KHpsINxGwAAQC7SBgAAkIu0AQAA5CJtAAAAuUgbAABALtIGAACQi7QBAADkIm0AAAC5SBsAAEAu0gYAAJCLtAEAAOQibQAAALlIGwAAQC7SBgAAkIu0AQAA5CJtAAAAuUgbAABALtIGAACQi7QBAADkIm0AAAC5SBsAAEAu0gYAAJDLQ+sCgGIkKyvr0KFDCQkJd+/e9fX19fPzq1OnTs2aNT08+E0E8FAu0HQ4TaGAU8vNzZ04ceLcuXPLli3brFmzcuXKXbp06U9k6b8AAAhTSURBVMSJEzk5OcHBwefOndO6QAB65DJNB2kDUEP//v03btz4/vvvG41GLy8vZea1a9fGjRv3888/a1sbAN1ymabDYLFYtK7BWRkMBuUFn6GLcfiejYmJCQ0NLfCLyNGjR3v37p2YmOiQDT2S8qNxxAIy0HTYwShRQLrY2FghRLVq1R5c1KhRo27duqleEQAn4EpNB2kDkM7NzU0IERsbm5aWlm+Rh4fHrFmztCgKgN65UtNB2gCka9q0qRAiKysrNDT08OHDWpcDwDm4UtNB2gCka926dc+ePYUQ58+fb9WqVUhIyPz582/cuKF1XQB0zZWaDkaJFh2jRF2VjD2bmZn55ptvbtiwwTqnZMmS/fr1i46ODgwMdNRWHolRooA8NB323oF2p8hIG65K3p7dvXv37NmzN2/ebDKZlDk+Pj6LFi3q27evYzf0MKQNQB6aDnvvQLtTZKQNVyV7z2ZkZKxdu3b69OnKVW2enp5xcXF16tR5cM309HSLxVKxYkVHbZq0AcijbdORl5d38eLFrKwsf3//Z599Vhlh6ihcAQs4Hz8/v+HDh58+fXrSpElCiLy8vHnz5j24WmZmZrNmzaZMmaJ6gQD0yE7T8fPPP/v5+U2YMGHNmjVDhgypXr267ckXPSBtANpwc3ObMmVKjx49hBDx8fEPrjBs2LCkpCTV6wKgawU2Hbdv3x49evTGjRu//PLLbdu2vfzyy+Hh4bq6rzlpA5Bu69atO3bsKHBRmzZtREH9k8uWLatQoYL0ygDoWOGbjlq1avXv39+6tFu3brm5uXv27FGhyEIibQDS/f777w/r1czOzhZC1KxZ03ZmQkLC3LlzP//8czWKA6BXhW86qlev3qBBA+tSd3d3IcS9e/fk11hYpA1ADYcOHTKbzflmms3m9evXCyHCw8NtZ7711lvz5s0rWbKkqiUC0J/CNx22Tp8+LYQICQmRXV7hkTYANcTHx7dt23b37t3WhiMxMfGVV16Ji4sbPny40imq+Mc//vHyyy83bNhQo0oB6Ejhmw5bq1ev7tSpk3IrUp3gifOAdGFhYeHh4fv27QsLC/Px8alateqNGzeSk5Nr1ao1f/78t99+27rmL7/8Ehsbu2XLFg2rBaAThW86bC1evDgpKUl5opt+cL+NouN+G65K3p69efPm1atXMzIy3NzcAgICKlWqZLs0Ozu7ffv2GzdutM43GAzvvPPOjBkzHFUA99sA5NGq6bC1ffv2sWPHbtmypUaNGg4sgLt7aYm04aq02rPLly8fPHhw6dKlrXOysrJKlChRqlSpffv2NW7c+Mk3QdoA5NH8j8LatWtnzJixfv16f39/x77zkzcdnEkB9KJ169bLly+3nRMeHt6+ffuIiAg1H4gAwBnNnj17165du3btsv3Goh/0bRSd5jEWkuhnz3ImBXAiGjYd06dPnzFjxgcffKBc+6qoWrVqx44dHfL+9G0AAFDc7d+///Lly8OGDbOd2bVrV0eljSdH30bR6ecbMBzLhfcsfRuAPDQddnC/DQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoAAABykTYAAIBcpA0AACAXaQMAAMhF2gAAAHKRNgAAgFykDQAAIBdpAwAAyEXaAAAAcnloXQCgXwaDQesSADgfmo4H0bcBAADkIm0AAAC5OJMC5GexWFTblrXHVc2NApBB5d9ipfVwlqaDvg0AACAXaQMAAMhF2gAAAHKRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoAAABykTYAAIBcpA0AACAXaQMAAMhF2gAAAHKRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoAAABykTYAAIBcpA0AACAXaQMAAMhF2gAAAHKRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoAAABykTYAXTCZTFqXAMBp5OTkKC+cpekgbQDaiImJ6dChg3UyICAgOjra2oIAQIFiYmIGDBhQpkwZZdLT0zM6Ojo9PV3bqh7JYLFYtK7BWRkMBuUFnyEei8lkCggISE1NLXDpqlWrBgwYoHJJAJxChw4dfvrppwIXzZw5c9SoUSrXU3ikjaIjbaBoYmJiQkNDH7a0YcOGJ0+eVLMeAE4hPj6+YcOGD1vq7++flJTk4eGhZkmFx5kUQG0jRoywszQuLi4+Pl61YgA4i4ULF9pZmpqaunPnTtWKeVz0bRQdfRsogsTExGrVqtlfJzw8fPXq1erUA8Ap5OTkWMdqPIyee0ZJG0VnTRsAAGguLCxs27Zt+jyZQtp4IgQOAIB+5OXl6TNt6LEmJ0JWw+MqTHeo0WiMjIxUpx4ATsH+tWyKMWPG6DNqCCHco6KitK4BKEZKlCjh5ua2b98+O+v8+OOPJUqUUKsiAE7Azc2tZMmS27Zts7POmjVrypUrp1pJj4UzKYDa7A8UZYgogALZ7xnV8xBRwRWwgPqCgoKMRqO/v/+Di8LCwqZMmaJ+SQD0z9vbe9WqVQU2HQ0bNty4caP6JRUefRuANkwm05EjR0aMGBEXFyeEMBqNw4cPr1ChgtZ1AdC7mJiYqKgo5aaiRqMxIiIiKChI66IegbQBaCw9Pb18+fK6HdsFQJ/S09NLly7t7e2tdSGFQtoAAAByMW4DAADIRdoAAABykTYAAIBcpA0AACAXaQMAAMhF2gAAAHKRNgAAgFykDQAAIBdpAwAAyEXaAAAAcpE2AACAXKQNAAAgF2kDAADIRdoAAABykTYAAIBcpA0AACAXaQMAAMhF2gAAAHL9DyaIHavuGmYMAAAAAElFTkSuQmCC"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The output voltage of a single-phase square-wave inverter contains",
     "options": [
      "Odd harmonics only",
      "Even harmonics only",
      "Both odd and even harmonics",
      "No harmonics"
     ],
     "answer": 0,
     "explanation": "A square wave has half-wave symmetry, so its Fourier series contains only odd harmonics: v<sub>o</sub> = Σ (4V<sub>dc</sub>/nπ) sin nωt, for n = 1, 3, 5, …<br>The amplitude of the n-th harmonic is 1/n of the fundamental. The lowest-order harmonic is the third and the THD is about 48%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A three-phase bridge inverter operating in the 180° conduction mode is fed from 300 V DC. The RMS value of the line-to-line output voltage is approximately",
     "options": [
      "300 V",
      "245 V",
      "141 V",
      "212 V"
     ],
     "answer": 1,
     "explanation": "In the 180° mode the line voltage is a quasi-square wave of amplitude V<sub>dc</sub> lasting 120° in each half-cycle.<br>V<sub>L(rms)</sub> = √(2/3) V<sub>dc</sub> = 0.8165 V<sub>dc</sub>.<br>V<sub>L</sub> = 0.8165 × 300 = 245 V.<br>(The phase voltage is (√2/3)V<sub>dc</sub> = 141 V.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a three-phase bridge inverter operating in the 120° conduction mode, the number of switches conducting at any instant is",
     "options": [
      "One",
      "Three",
      "Four",
      "Two"
     ],
     "answer": 3,
     "explanation": "Each switch conducts for 120° and the six switches are fired at intervals of 60°. At any instant 120°/60° = 2 switches conduct, one from the upper group and one from the lower group.<br>(In the 180° mode three switches conduct at any instant.)"
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The line voltage of a three-phase six-step inverter does not contain",
     "options": [
      "The fifth harmonic",
      "The seventh harmonic",
      "Triplen (third and its multiples) harmonics",
      "The eleventh harmonic"
     ],
     "answer": 2,
     "explanation": "The harmonics present are of the order n = 6k ± 1, i.e. 5, 7, 11, 13, …<br>Even harmonics are absent because of half-wave symmetry, and the triplen harmonics (3, 9, 15, …) cancel in the line voltages of a three-phase system."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In single-pulse width modulation of a single-phase inverter, the third harmonic is eliminated from the output voltage when the pulse width is",
     "options": [
      "120°",
      "60°",
      "90°",
      "180°"
     ],
     "answer": 0,
     "explanation": "For a single pulse of width 2d per half-cycle, the n-th harmonic amplitude is (4V<sub>dc</sub>/nπ) sin(nd).<br>It is zero when nd = π, i.e. when the pulse width 2d = 2π/n.<br>For n = 3: pulse width = 360°/3 = 120°.<br>The RMS fundamental is then (4V<sub>dc</sub>/(√2 π)) sin 60° = 0.78 V<sub>dc</sub>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A single-phase full-bridge inverter using sinusoidal PWM is fed from 300 V DC and operates with a modulation index of 0.8. The RMS value of the fundamental output voltage is approximately",
     "options": [
      "240 V",
      "169.7 V",
      "300 V",
      "84.9 V"
     ],
     "answer": 1,
     "explanation": "For sinusoidal PWM with a modulation index m ≤ 1, the peak fundamental output of a full-bridge inverter is mV<sub>dc</sub>.<br>Peak fundamental = 0.8 × 300 = 240 V.<br>RMS fundamental = 240/√2 = 169.7 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The main advantage of sinusoidal pulse width modulation over square-wave operation of an inverter is that",
     "options": [
      "The switching losses are reduced",
      "The fundamental output voltage is increased",
      "No DC source is required",
      "The lower-order harmonics are eliminated and the remaining harmonics are shifted to high frequencies near the carrier frequency"
     ],
     "answer": 3,
     "explanation": "In SPWM a sinusoidal reference is compared with a high-frequency triangular carrier. Both the magnitude and the frequency of the output are controlled within the inverter itself.<br>The harmonics appear as sidebands around the carrier frequency and its multiples, where they are easily filtered by a small filter or by the load inductance.<br>The price is a higher switching loss and a lower maximum fundamental voltage than with square-wave operation."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Load commutation of the thyristors in a single-phase full-bridge inverter is possible when the load is",
     "options": [
      "Purely resistive",
      "Purely inductive",
      "An underdamped RLC load drawing a leading current",
      "A highly inductive RL load"
     ],
     "answer": 2,
     "explanation": "For load commutation the load current must fall to zero and reverse before the voltage reverses, i.e. the current must lead the voltage.<br>This occurs with an underdamped RLC (series resonant) load operated above its resonant condition for leading power factor. The reverse current then flows in the feedback diodes and reverse biases the thyristors.<br>With resistive or lagging loads, forced commutation is essential."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Assertion (A) : An on-line UPS provides zero transfer time when the mains supply fails.<br>Reason (R) : In an on-line UPS the load is always supplied by the inverter, which is fed from the rectifier and the battery.",
     "options": [
      "Both (A) and (R) are true and (R) is the correct explanation of (A)",
      "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
      "(A) is true but (R) is false",
      "(A) is false but (R) is true"
     ],
     "answer": 0,
     "explanation": "In an on-line (double conversion) UPS the mains is rectified, the DC charges the battery and feeds the inverter, and the inverter supplies the load continuously.<br>When the mains fails, the battery simply takes over the DC bus; there is no switching in the load circuit, so the transfer time is zero.<br>Both statements are true and (R) explains (A)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In an off-line (standby) UPS, under normal conditions the load is supplied",
     "options": [
      "By the inverter continuously",
      "Directly from the mains, with the inverter coming in only when the mains fails",
      "By the battery directly",
      "By a diesel generator"
     ],
     "answer": 1,
     "explanation": "Normally the load is connected to the mains through a transfer switch while the battery is kept charged.<br>On mains failure the transfer switch connects the load to the inverter. There is a transfer time of a few milliseconds.<br>It is cheaper and more efficient than an on-line UPS but gives less protection."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A UPS supplies a load of 1 kVA at 0.8 power factor from a 48 V battery bank. If the inverter efficiency is 80%, the current drawn from the battery is approximately",
     "options": [
      "16.7 A",
      "26 A",
      "13.3 A",
      "20.8 A"
     ],
     "answer": 3,
     "explanation": "Load power = 1000 × 0.8 = 800 W.<br>Power drawn from the battery = 800/0.8 = 1000 W.<br>Battery current = 1000/48 = 20.8 A."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In an electric drive, the function of the power modulator is to",
     "options": [
      "Convert mechanical energy into electrical energy",
      "Measure the speed of the motor",
      "Modulate the flow of power from the source to the motor so as to give the required speed-torque characteristics",
      "Store energy for use during supply failure"
     ],
     "answer": 2,
     "explanation": "An electric drive consists of the source, power modulator, motor, load, sensing unit and control unit.<br>The power modulator (converter, chopper, inverter or AC voltage controller) converts the source energy into the form required by the motor and controls it according to the commands of the control unit.<br>It also limits the currents during starting, braking and speed reversal."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The fundamental torque equation of a motor-load system with constant inertia J is",
     "options": [
      "T = T<sub>L</sub> + J dω/dt",
      "T = T<sub>L</sub> − J dω/dt",
      "T = J ω",
      "T = T<sub>L</sub> × J dω/dt"
     ],
     "answer": 0,
     "explanation": "The motor torque T is balanced by the load torque T<sub>L</sub> and the dynamic (inertia) torque J dω/dt.<br>T = T<sub>L</sub> + J dω/dt.<br>The drive accelerates when T &gt; T<sub>L</sub>, decelerates when T &lt; T<sub>L</sub> and runs at a steady speed when T = T<sub>L</sub>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A motor develops a torque of 50 N·m while driving a load torque of 30 N·m. If the total moment of inertia is 2 kg·m<sup>2</sup>, the angular acceleration of the drive is",
     "options": [
      "40 rad/s<sup>2</sup>",
      "10 rad/s<sup>2</sup>",
      "25 rad/s<sup>2</sup>",
      "15 rad/s<sup>2</sup>"
     ],
     "answer": 1,
     "explanation": "T − T<sub>L</sub> = J dω/dt.<br>dω/dt = (T − T<sub>L</sub>)/J = (50 − 30)/2 = 10 rad/s<sup>2</sup>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The load torque of a fan or a centrifugal pump varies with speed as",
     "options": [
      "T<sub>L</sub> = constant",
      "T<sub>L</sub> ∝ ω",
      "T<sub>L</sub> ∝ 1/ω",
      "T<sub>L</sub> ∝ ω<sup>2</sup>"
     ],
     "answer": 3,
     "explanation": "Fans, blowers and centrifugal pumps: T<sub>L</sub> ∝ ω<sup>2</sup> (and power ∝ ω<sup>3</sup>).<br>Constant torque: hoists, conveyors, cranes.<br>T<sub>L</sub> ∝ ω: viscous friction, eddy-current brake. T<sub>L</sub> ∝ 1/ω (constant power): winders and coilers."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The four quadrants of operation of an electric drive are shown in the figure. Operation in quadrant II represents",
     "options": [
      "Forward motoring",
      "Reverse motoring",
      "Forward braking",
      "Reverse braking"
     ],
     "answer": 2,
     "explanation": "Quadrant I: speed and torque both positive: forward motoring.<br>Quadrant II: speed positive, torque negative: the torque opposes the motion, so the machine works as a brake (generator) in the forward direction: forward braking. Quadrant III: speed and torque both negative: reverse motoring.<br>Quadrant IV: speed negative, torque positive: reverse braking.",
     "figures": [
      "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAnwAAAHcCAIAAADDe+ByAAAACXBIWXMAAB7CAAAewgFu0HU+AAAckElEQVR4nO3df5BVdf348fddFthlXUGEYAUFQVmNlAjFKC0tJMec1DIVMbUhNcqsnKZsjOyXv8pyssIflZqp6GRjWOmojZhAOlr5AxWQ0M1FFwVXBMSF/XE/f5y+d/a7q8sCu6+7uzwef9177vue+1708OSce87ZXD6fTwBA9ysp9gQAYFchugAQRHQBIIjoAkAQ0QWAIKILAEFEFwCCiC4ABBFdAAgiugAQRHQBIIjoAkAQ0QWAIKILAEFEFwCCiC4ABBFdAAgiugAQRHQBIIjoQq+xZMmSYk8B2CmiC73Gl770Jd2FXk10oXeoqal5+umnf/WrXxV7IsCOE13oHW6++eaU0vz58996661izwXYQbl8Pl/sOQDb0NTU1L9//+zxL37xi/POO6+48+kmr7766iOPPJI9HjRo0IwZM4o7H+hyogu9wD333PPJT34yezxy5Mi6urodW8/SpUufeOKJdevW9e/ff8iQIfvss89BBx00dOjQrpvpTlm7du3dd9+9cOHCW2+9dcyYMTU1NcWeEXQx0YVeYNKkSU8//XTh6eLFiz/84Q9v1xqWLFkyZ86cZ555ZurUqfvuu++mTZtWrFixcuXKlNItt9wya9asLp7xTnjooYeOOuoo0aVPKi32BIBtyE6har3kV7/61XZF99FHH/34xz8+fPjwpUuXTpw4sbD8/vvvP+WUUxobG7tsrkCHnEgFPV12ClVr23s61dy5c7ds2XLZZZe1Lm5KacaMGYcffngXTBHoHNGFHq2pqeniiy9uv/zGG2/s/Eoee+yxlNK4cePavzRr1qyxY8fu6Oy6RUmJv5fosxxehh7t/vvvf8fll1xySefPYc4ydvfdd3/oQx9q89Kpp55aePzWW2+98cYbKaVcLjdq1KhVq1Y98sgjGzduHDt27FFHHVVWVtZ+zTU1NUuWLHnzzTdHjBjx0Y9+dNiwYW0GbNmyZfHixatWrerXr9/73ve+qVOn5nK5NmMaGhqWLFny4osvNjU17bnnnm+//XYnfy7offJAD3bwwQe/28a7ePHiTq7kYx/7WPaWCy+8cMOGDe827LHHHjvxxBOzkccee2xJScnuu++eNXKvvfZauHBh68Fvv/32GWeckcvlpk2bdtppp40ePbqsrOxnP/tZ6zH333//qFGjhgwZMnPmzOnTp5eUlBx66KEvvfRS6zG33nrr8OHDy8vLjz322FmzZp1wwgkHHnhgSmnMmDGd/OmgFxFd6LlefPHFDv7FPHPmzE6u57HHHhswYED2rsGDB5933nmPPPLIO44s7GX+9a9/bWxszOfz9fX1c+bMSSlVVFS88MILhZGnnXZaSumiiy7KntbX11dXV6eU7rnnnmzJ0qVLBwwYMHLkyNra2mzJvHnzUkqHHXZYYSV//OMfC3vVhYULFy4UXfoq0YWe6/vf/37HR6o2bdrUyVXdeeedbY79Tpw48be//W2bYYXo1tXVtV4+bdq0lNLZZ5+dPX3mmWeyfjc0NBTGXHXVVSmlY445Jnt60kknpZQuv/zywoDm5ubsmuBHH300e7r33nunlG655ZbWnyW69GFOWIAe6t1OoWqt86dTfeYzn1mxYsWPfvSjwmlTzz777OzZs2fMmLFx48Ztvv30009PKd19993Z0z//+c8ppalTpw4cOLAw5qCDDkopZbeUamlpueeee1JKRxxxRGFASUnJe9/73sKYJUuW1NbWlpaWnnDCCZ38KaC3E13ood7tFKrWLrnkks6vcOjQoRdddNELL7ywaNGis846q7S0NKX0wAMPfPnLX97me7Ovll999dX6+vqU0nPPPZdSqqioqGll8+bNKaU333xz69athaeNjY2tx2RHuV977bWU0r///e+U0tixYysqKjr/U0Cv5uxl6KG+/e1vb3PMmjVrlixZsl03ysjlcocffvjhhx9+4YUXHn300bW1tbfddttVV1215557dvCuPfbYI3uwfv36oUOHZic533fffR/84AdbDxsxYkRKqampKRuQUvrsZz/b5hKgESNGZCdCr127NqXUc25CCQFEF3qi9nehejfbe3eqgurq6gULFnzgAx9obm5etmxZx3fJKNy1KttV7devX0pp5syZv/3tb99xfDYgpfSvf/0r++K2vZaWlpRS+yuIoA9zeBl6ovZ3oXo3nbk71Ve/+tV3XD558uTdd989pZTf1j3Y161bl1IqLS0dPnx4SinbLc4ONb+jwn5zB2Oyvedsfxd2EaILPU5nTqFqbZunU91www1r1qxpv7yxsbGhoSGltN9++3W8hqeeeiqlNHny5OzMqewr3n/961/vNn7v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"
     ]
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "An operating point of a motor-load system is stable in the steady state if",
     "options": [
      "dT<sub>L</sub>/dω &gt; dT/dω",
      "dT<sub>L</sub>/dω &lt; dT/dω",
      "dT<sub>L</sub>/dω = dT/dω",
      "T is always greater than T<sub>L</sub>"
     ],
     "answer": 0,
     "explanation": "Suppose a disturbance increases the speed slightly. For the speed to return to its original value, the load torque must then exceed the motor torque.<br>This requires the load torque to rise faster with speed than the motor torque: dT<sub>L</sub>/dω &gt; dT/dω at the operating point."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A motor with a moment of inertia of 0.5 kg·m<sup>2</sup> drives a load of moment of inertia 8 kg·m<sup>2</sup> through a reduction gear, the load running at one-fourth of the motor speed. The equivalent moment of inertia referred to the motor shaft is",
     "options": [
      "8.5 kg·m<sup>2</sup>",
      "1.0 kg·m<sup>2</sup>",
      "2.5 kg·m<sup>2</sup>",
      "0.53 kg·m<sup>2</sup>"
     ],
     "answer": 1,
     "explanation": "J<sub>eq</sub> = J<sub>m</sub> + a<sup>2</sup>J<sub>L</sub>, where a = load speed/motor speed.<br>a = 1/4, so a<sup>2</sup> = 1/16.<br>J<sub>eq</sub> = 0.5 + 8/16 = 0.5 + 0.5 = 1.0 kg·m<sup>2</sup>."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a separately excited DC motor drive, speeds below the base speed are obtained by",
     "options": [
      "Field weakening at rated armature voltage",
      "Increasing the field current above its rated value",
      "Adding resistance in the field circuit",
      "Armature voltage control at rated field"
     ],
     "answer": 3,
     "explanation": "Below base speed the field is kept at its rated value and the armature voltage is varied: the constant-torque region.<br>Above base speed the armature voltage is held at its rated value and the field is weakened: the constant-power region."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A separately excited DC motor is fed from a single-phase full converter connected to a 230 V RMS supply. With continuous armature current at a firing angle of 30°, the armature terminal voltage is approximately",
     "options": [
      "207 V",
      "103.5 V",
      "179.3 V",
      "193 V"
     ],
     "answer": 2,
     "explanation": "V<sub>a</sub> = (2V<sub>m</sub>/π) cos α.<br>2V<sub>m</sub>/π = (2 × 325.3)/3.1416 = 207 V.<br>V<sub>a</sub> = 207 × cos 30° = 207 × 0.866 = 179.3 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A separately excited DC motor has a motor constant of 1.5 V·s/rad (equal to 1.5 N·m/A). When it drives a load torque of 45 N·m, the armature current is",
     "options": [
      "30 A",
      "67.5 A",
      "15 A",
      "45 A"
     ],
     "answer": 0,
     "explanation": "Torque T = K<sub>m</sub>I<sub>a</sub>.<br>I<sub>a</sub> = T/K<sub>m</sub> = 45/1.5 = 30 A."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The motor of the previous question (K<sub>m</sub> = 1.5 V·s/rad, I<sub>a</sub> = 30 A) has an armature resistance of 1 Ω. The armature voltage required to run it at 1000 rpm is approximately",
     "options": [
      "157 V",
      "187 V",
      "127 V",
      "220 V"
     ],
     "answer": 1,
     "explanation": "ω = 2πN/60 = 2π × 1000/60 = 104.72 rad/s.<br>Back EMF E<sub>b</sub> = K<sub>m</sub>ω = 1.5 × 104.72 = 157.1 V.<br>V<sub>a</sub> = E<sub>b</sub> + I<sub>a</sub>R<sub>a</sub> = 157.1 + 30 × 1 = 187.1 V ≈ 187 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A chopper fed from a 220 V DC source supplies a separately excited DC motor. At a duty cycle of 0.6 the armature current is 20 A and the armature resistance is 0.5 Ω. The back EMF of the motor is",
     "options": [
      "132 V",
      "142 V",
      "210 V",
      "122 V"
     ],
     "answer": 3,
     "explanation": "Average armature voltage V<sub>a</sub> = D V<sub>s</sub> = 0.6 × 220 = 132 V.<br>E<sub>b</sub> = V<sub>a</sub> − I<sub>a</sub>R<sub>a</sub> = 132 − 20 × 0.5 = 132 − 10 = 122 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A chopper-fed separately excited DC motor with negligible armature resistance and constant field runs at 1200 rpm when the duty cycle is 0.8. Its speed at a duty cycle of 0.5 is",
     "options": [
      "1920 rpm",
      "600 rpm",
      "750 rpm",
      "960 rpm"
     ],
     "answer": 2,
     "explanation": "With negligible armature resistance, E<sub>b</sub> = V<sub>a</sub> = D V<sub>s</sub>, and with constant flux the speed is proportional to E<sub>b</sub>.<br>N ∝ D.<br>N<sub>2</sub> = N<sub>1</sub> × D<sub>2</sub>/D<sub>1</sub> = 1200 × 0.5/0.8 = 750 rpm."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The chopper configuration that permits operation of a DC motor drive in all four quadrants is the",
     "options": [
      "Class E chopper",
      "Class A chopper",
      "Class B chopper",
      "Class C chopper"
     ],
     "answer": 0,
     "explanation": "Class A: first quadrant (motoring). Class B: second quadrant (regenerative braking). Class C: first and second quadrants. Class D: first and fourth quadrants.<br>Class E: all four quadrants (forward and reverse motoring and braking), using four switches and four diodes in a bridge."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Discontinuous armature current in a converter-fed DC motor drive results in",
     "options": [
      "Improved speed regulation",
      "Poor speed regulation, with the speed rising sharply at light loads",
      "Zero torque ripple",
      "A higher input power factor"
     ],
     "answer": 1,
     "explanation": "At light loads the armature current becomes discontinuous. During the zero-current intervals the armature voltage equals the back EMF, so the average armature voltage rises above (2V<sub>m</sub>/π) cos α.<br>The no-load speed is therefore much higher and the speed drops steeply with load: poor speed regulation.<br>It is avoided by adding inductance in the armature circuit or by using a freewheeling diode or a higher pulse number."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a closed-loop DC motor drive with an inner current loop and an outer speed loop, the inner current loop",
     "options": [
      "Sets the reference speed",
      "Measures the field flux",
      "Eliminates the need for a converter",
      "Limits the armature current to a safe value and improves the dynamic response"
     ],
     "answer": 3,
     "explanation": "The speed controller output is the current (torque) reference, which is limited to the maximum permissible value.<br>The fast inner loop makes the armature current follow this reference, so the converter and the motor are protected during starting, speed reversal and overloads.<br>It also makes the response to supply voltage disturbances faster."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "Speed control of an induction motor by stator voltage control is best suited to loads whose torque varies as",
     "options": [
      "T<sub>L</sub> = constant",
      "T<sub>L</sub> ∝ 1/ω",
      "T<sub>L</sub> ∝ ω<sup>2</sup>",
      "T<sub>L</sub> ∝ 1/ω<sup>2</sup>"
     ],
     "answer": 2,
     "explanation": "The motor torque is proportional to V<sup>2</sup>, so at reduced voltage the available torque is small and the slip, and hence the rotor copper loss (s × air-gap power), is large. With a fan or pump load (T<sub>L</sub> ∝ ω<sup>2</sup>) the torque required falls rapidly as the speed is reduced, so the losses stay within limits.<br>The method is used for fan, pump and blower drives of low power, and in soft starters."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "If the stator voltage of an induction motor is reduced to 80% of its rated value at constant frequency, the torque developed at a given slip becomes",
     "options": [
      "64% of its original value",
      "80% of its original value",
      "89% of its original value",
      "51% of its original value"
     ],
     "answer": 0,
     "explanation": "At a given slip and frequency, T ∝ V<sup>2</sup>.<br>T<sub>2</sub>/T<sub>1</sub> = (0.8)<sup>2</sup> = 0.64, i.e. 64%."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In V/f control of an induction motor below the base speed, the ratio V/f is kept constant in order to",
     "options": [
      "Keep the slip constant",
      "Keep the air-gap flux, and hence the maximum torque, constant",
      "Reduce the supply harmonics",
      "Keep the stator current zero"
     ],
     "answer": 1,
     "explanation": "Air-gap flux φ ∝ E/f ≈ V/f.<br>If the frequency alone were reduced, the flux would increase and saturate the core; if the voltage alone were reduced, the flux and the torque capability would fall.<br>Keeping V/f constant maintains rated flux, so the maximum torque is nearly the same at all speeds below base speed (constant-torque operation)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 400 V, 50 Hz induction motor is operated at 30 Hz with constant V/f control. The voltage to be applied is",
     "options": [
      "400 V",
      "667 V",
      "120 V",
      "240 V"
     ],
     "answer": 3,
     "explanation": "V/f = 400/50 = 8 V/Hz.<br>At 30 Hz: V = 8 × 30 = 240 V."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "A 4-pole induction motor is fed from an inverter at 30 Hz and runs with a slip speed of 30 rpm. The speed of the motor is",
     "options": [
      "900 rpm",
      "1470 rpm",
      "870 rpm",
      "930 rpm"
     ],
     "answer": 2,
     "explanation": "Synchronous speed N<sub>s</sub> = 120f/P = 120 × 30/4 = 900 rpm.<br>Motor speed = N<sub>s</sub> − slip speed = 900 − 30 = 870 rpm."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In V/f control of an induction motor at very low frequencies, the applied voltage is boosted above the value given by the constant V/f ratio in order to",
     "options": [
      "Compensate for the stator resistance drop",
      "Reduce the motor speed",
      "Increase the slip",
      "Reduce the stator current"
     ],
     "answer": 0,
     "explanation": "At low frequency the reactances are small, and the stator resistance drop I<sub>1</sub>R<sub>1</sub> becomes a significant fraction of the small applied voltage.<br>The air-gap EMF and flux would therefore fall, reducing the maximum torque. A voltage boost keeps E/f, and hence the flux, constant at low speeds."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "When an induction motor under V/f control is operated above its base speed, the stator voltage is held at its rated value. In this region the motor operates with",
     "options": [
      "Constant flux and constant torque",
      "Reduced flux, in the constant-power (field-weakening) mode",
      "Increased flux and increased torque",
      "Zero slip"
     ],
     "answer": 1,
     "explanation": "The voltage cannot exceed the rated value, so above base frequency V/f decreases and the flux falls.<br>The maximum torque falls approximately as 1/f<sup>2</sup> and the available torque as 1/f, while the power remains nearly constant: the field-weakening region."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "The speed of a synchronous motor fed from a variable frequency inverter can be controlled only by varying the",
     "options": [
      "Stator voltage",
      "Field current",
      "Load torque",
      "Supply frequency"
     ],
     "answer": 3,
     "explanation": "A synchronous motor runs only at the synchronous speed N<sub>s</sub> = 120f/P.<br>Its speed is therefore controlled by the frequency of the inverter; the voltage is varied with the frequency (V/f control) to keep the flux constant.<br>Example: a 6-pole motor at 40 Hz runs at 120 × 40/6 = 800 rpm."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the true synchronous (open-loop V/f) mode of control of a synchronous motor, the inverter frequency",
     "options": [
      "Is determined by a rotor position sensor",
      "Is equal to the slip frequency",
      "Is set by an independent oscillator and must be changed gradually",
      "Is always fixed at 50 Hz"
     ],
     "answer": 2,
     "explanation": "In the true synchronous mode the frequency command comes from an independent oscillator, and the motor speed follows it exactly.<br>If the frequency is changed faster than the rotor can follow, the load angle exceeds its limit and the motor falls out of step. Hunting can also occur.<br>The mode is used for multi-motor drives needing exact speed matching, as in fibre spinning and paper mills."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In the self-controlled mode of a synchronous motor drive, the inverter frequency is controlled by",
     "options": [
      "Signals from a rotor position sensor (or the induced voltages), so that the stator field stays locked to the rotor",
      "An independent oscillator",
      "The supply frequency",
      "The load torque directly"
     ],
     "answer": 0,
     "explanation": "The firing pulses of the inverter are derived from the rotor position, so the stator frequency always equals the rotor (electrical) speed.<br>The motor cannot pull out of step and does not hunt. The drive behaves like a DC motor, the inverter and the position sensor acting as an electronic commutator (commutatorless DC motor)."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a load-commutated inverter fed synchronous motor drive, the thyristors of the inverter are commutated by the motor induced voltages. For this, the motor must operate at",
     "options": [
      "A lagging power factor",
      "A leading power factor",
      "Zero speed",
      "Unity power factor exactly"
     ],
     "answer": 1,
     "explanation": "For natural commutation by the motor voltages, the current must be transferred to the incoming thyristor before the corresponding motor voltage reverses, i.e. the current must lead the voltage.<br>The motor is therefore over-excited to work at a leading power factor. At very low speeds the induced voltages are too small, and forced (pulsed) commutation is used for starting."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In a load-commutated inverter fed synchronous motor drive operating at 50 Hz, the thyristors have a turn-off time of 200 μs. The minimum margin angle required for successful commutation is",
     "options": [
      "36°",
      "0.36°",
      "1.8°",
      "3.6°"
     ],
     "answer": 3,
     "explanation": "The margin angle γ is the angle for which the outgoing thyristor remains reverse biased after its current has fallen to zero.<br>For successful commutation, γ ≥ ωt<sub>q</sub>.<br>ωt<sub>q</sub> = 360° × f × t<sub>q</sub> = 360 × 50 × 200 × 10<sup>−6</sup> = 3.6°."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In margin angle control of a load-commutated synchronous motor drive, the margin angle is held constant at its minimum safe value in order to",
     "options": [
      "Make the motor run at a lagging power factor",
      "Reduce the motor speed",
      "Obtain the best possible power factor and torque per ampere while ensuring reliable commutation",
      "Eliminate the need for a DC link"
     ],
     "answer": 2,
     "explanation": "A large commutation lead angle makes commutation safe but makes the motor power factor more leading, which reduces the torque per ampere and increases the losses. With margin angle control the commutation lead angle β is adjusted with the load (as the overlap angle changes), so that the margin angle γ = β − μ stays at the minimum value needed for the thyristor turn-off time.<br>The motor then works at the highest possible power factor consistent with reliable commutation."
    },
    {
     "type": "mcq",
     "marks": 1.5,
     "text": "In power factor control of a synchronous motor drive, the motor is operated at the desired power factor by controlling the",
     "options": [
      "Field excitation according to the load",
      "Supply frequency",
      "Number of poles",
      "Stator resistance"
     ],
     "answer": 0,
     "explanation": "For a given load the power factor of a synchronous motor depends on its field current: under-excitation gives a lagging and over-excitation a leading power factor. In power factor control the field current is adjusted as the load changes so that the power factor remains at the set value: unity for minimum stator current and losses with a self-commutated inverter, or slightly leading for a load-commutated inverter."
    }
   ]
  }
 ]
};
